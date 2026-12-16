import Foundation
import PDFKit
import AppKit

struct CLIArgs {
    var pdfPath: String = ""
    var outDir: String = ""
    var pages: [Int] = []
    var dpi: CGFloat = 180.0
}

func parsePageSpec(_ spec: String) -> [Int] {
    var result: [Int] = []
    for part in spec.split(separator: ",") {
        let trimmed = part.trimmingCharacters(in: .whitespaces)
        if trimmed.contains("-") {
            let bounds = trimmed.split(separator: "-")
            if bounds.count == 2, let a = Int(bounds[0]), let b = Int(bounds[1]), a <= b {
                result.append(contentsOf: a...b)
            }
        } else if let n = Int(trimmed) {
            result.append(n)
        }
    }
    return Array(Set(result)).sorted()
}

func parseArgs() -> CLIArgs? {
    let args = CommandLine.arguments
    var cfg = CLIArgs()
    var i = 1
    while i < args.count {
        switch args[i] {
        case "--pdf":
            if i + 1 < args.count { cfg.pdfPath = args[i + 1]; i += 1 }
        case "--out":
            if i + 1 < args.count { cfg.outDir = args[i + 1]; i += 1 }
        case "--pages":
            if i + 1 < args.count { cfg.pages = parsePageSpec(args[i + 1]); i += 1 }
        case "--dpi":
            if i + 1 < args.count, let v = Double(args[i + 1]) { cfg.dpi = CGFloat(v); i += 1 }
        default:
            break
        }
        i += 1
    }
    if cfg.pdfPath.isEmpty || cfg.outDir.isEmpty || cfg.pages.isEmpty {
        return nil
    }
    return cfg
}

func renderPage(_ page: PDFPage, to outURL: URL, dpi: CGFloat) -> Bool {
    let bounds = page.bounds(for: .mediaBox)
    let scale = dpi / 72.0
    let width = max(1, Int((bounds.width * scale).rounded()))
    let height = max(1, Int((bounds.height * scale).rounded()))

    guard let rep = NSBitmapImageRep(
        bitmapDataPlanes: nil,
        pixelsWide: width,
        pixelsHigh: height,
        bitsPerSample: 8,
        samplesPerPixel: 4,
        hasAlpha: true,
        isPlanar: false,
        colorSpaceName: .deviceRGB,
        bytesPerRow: 0,
        bitsPerPixel: 0
    ) else { return false }

    rep.size = NSSize(width: CGFloat(width), height: CGFloat(height))
    NSGraphicsContext.saveGraphicsState()
    guard let ctx = NSGraphicsContext(bitmapImageRep: rep) else {
        NSGraphicsContext.restoreGraphicsState()
        return false
    }
    NSGraphicsContext.current = ctx
    let cg = ctx.cgContext
    cg.setFillColor(NSColor.white.cgColor)
    cg.fill(CGRect(x: 0, y: 0, width: width, height: height))
    cg.saveGState()
    cg.scaleBy(x: scale, y: scale)
    page.draw(with: .mediaBox, to: cg)
    cg.restoreGState()
    NSGraphicsContext.restoreGraphicsState()

    guard let pngData = rep.representation(using: .png, properties: [:]) else { return false }
    do {
        try pngData.write(to: outURL)
        return true
    } catch {
        return false
    }
}

guard let cfg = parseArgs() else {
    fputs("Usage: swift inspect_pdf_pages.swift --pdf <path> --out <dir> --pages <1,2,5-7> [--dpi 180]\n", stderr)
    exit(2)
}

guard let doc = PDFDocument(url: URL(fileURLWithPath: cfg.pdfPath)) else {
    fputs("Failed to open PDF: \(cfg.pdfPath)\n", stderr)
    exit(1)
}

let outDirURL = URL(fileURLWithPath: cfg.outDir, isDirectory: true)
try FileManager.default.createDirectory(at: outDirURL, withIntermediateDirectories: true)

print("PDF: \(cfg.pdfPath) | totalPages=\(doc.pageCount)")
for p in cfg.pages {
    if p < 1 || p > doc.pageCount {
        print("p.\(p): OUT_OF_RANGE")
        continue
    }
    guard let page = doc.page(at: p - 1) else {
        print("p.\(p): NIL_PAGE")
        continue
    }
    let rawText = (page.string ?? "")
        .replacingOccurrences(of: "\r\n", with: " ")
        .replacingOccurrences(of: "\n", with: " ")
        .trimmingCharacters(in: .whitespacesAndNewlines)
    let preview = String(rawText.prefix(120))
    let outFile = outDirURL.appendingPathComponent(String(format: "%04d.png", p))
    let ok = renderPage(page, to: outFile, dpi: cfg.dpi)
    print("p.\(String(format: "%04d", p)) | rendered=\(ok) | textLen=\(rawText.count) | preview=\(preview)")
}
