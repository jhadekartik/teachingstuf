import Foundation
import PDFKit

let args = CommandLine.arguments
guard args.count >= 3 else {
    print("Usage: swift extract_pdf_text.swift <pdf_path> <out_txt>")
    exit(1)
}
guard let doc = PDFDocument(url: URL(fileURLWithPath: args[1])) else {
    print("Failed to open PDF")
    exit(1)
}
var out = "TOTAL_PAGES: \(doc.pageCount)\n"
for i in 0..<doc.pageCount {
    let txt = doc.page(at: i)?.string ?? ""
    out += "\n=== PDF PAGE \(i + 1) ===\n\(txt)\n"
}
try out.write(toFile: args[2], atomically: true, encoding: .utf8)
print("Extracted \(doc.pageCount) pages to \(args[2])")
