from PIL import Image

def combine_images(regular_img_path, qrcode_img_path, output_path):
    try:
        # 打开两张素材图片
        img_regular = Image.open(regular_img_path)
        img_qrcode = Image.open(qrcode_img_path)
        
        # 检查原图尺寸是否小于二维码尺寸
        if img_regular.width < img_qrcode.width or img_regular.height < img_qrcode.height:
            print(f"错误：原图尺寸({img_regular.width}x{img_regular.height})小于二维码尺寸({img_qrcode.width}x{img_qrcode.height})")
            print("请使用尺寸不小于二维码的原图重试")
            return False
        
        # 创建新图片，使用RGBA模式
        img_mix = Image.new("RGBA", (img_regular.width, img_regular.height))
        
        # 获取二维码图片的宽高
        qr_width, qr_height = img_qrcode.size
        
        # 填充新图片上的每一个像素
        for w in range(img_mix.width):
            for h in range(img_mix.height):
                pxl_regular = img_regular.getpixel((w, h))
                
                # 检查当前坐标是否在二维码范围内
                if w < qr_width and h < qr_height:
                    pxl_qrcode = img_qrcode.getpixel((w, h))
                    
                    if pxl_qrcode[0] > 200:  # 二维码白色区域
                        # 直接复制原图像素，不透明
                        img_mix.putpixel((w, h), (pxl_regular[0], pxl_regular[1], pxl_regular[2], 255))
                    else:  # 二维码黑色区域
                        # 半透明处理
                        alpha = 150  # 约60%透明度
                        # 计算合成后的像素值
                        r = int((pxl_regular[0] - (255 - alpha)) / alpha * 255)
                        g = int((pxl_regular[1] - (255 - alpha)) / alpha * 255)
                        b = int((pxl_regular[2] - (255 - alpha)) / alpha * 255)
                        # 确保像素值在有效范围内
                        r = max(0, min(255, r))
                        g = max(0, min(255, g))
                        b = max(0, min(255, b))
                        img_mix.putpixel((w, h), (r, g, b, alpha))
                else:
                    # 超出二维码范围的区域，直接使用原图像素
                    img_mix.putpixel((w, h), (pxl_regular[0], pxl_regular[1], pxl_regular[2], 255))
        
        # 保存图片
        img_mix.save(output_path)
        print(f"生成完毕，合成图片已保存至：{output_path}")
        return True
        
    except FileNotFoundError as e:
        print(f"错误：找不到文件 - {e.filename}")
        return False
    except Exception as e:
        print(f"发生错误：{str(e)}")
        return False

if __name__ == "__main__":
    # 图片路径
    regular_image_path = "test.jpg"
    qrcode_image_path = "二维码.jpg"
    output_image_path = "./合成图片.png"
    
    # 执行合成
    combine_images(regular_image_path, qrcode_image_path, output_image_path)
