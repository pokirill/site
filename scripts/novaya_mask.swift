import Foundation; import Vision; import CoreImage; import ImageIO; import UniformTypeIdentifiers
let ctx=CIContext()
for f in CommandLine.arguments.dropFirst(){
  let ci=CIImage(contentsOf:URL(fileURLWithPath:f))!; let h=VNImageRequestHandler(ciImage:ci); let r=VNGenerateForegroundInstanceMaskRequest()
  try h.perform([r]); guard let o=r.results?.first else {print("нет",f);continue}
  let m=try o.generateScaledMaskForImage(forInstances:o.allInstances,from:h); let i=CIImage(cvPixelBuffer:m)
  let cg=ctx.createCGImage(i,from:i.extent,format:.L8,colorSpace:CGColorSpace(name:CGColorSpace.linearGray)!)!
  let d=CGImageDestinationCreateWithURL(URL(fileURLWithPath:f.replacingOccurrences(of:".png",with:"_mask.png")) as CFURL,UTType.png.identifier as CFString,1,nil)!; CGImageDestinationAddImage(d,cg,nil); CGImageDestinationFinalize(d); print(f,o.allInstances.count,cg.width,cg.height)
}
