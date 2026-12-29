"""One second smoke test of real frames, caption font, x264 and the generated speech track."""
from press99 import S,url,sync_playwright,sp,P,base64,json
from PIL import Image,ImageDraw
import argparse,time
def main():
 ap=argparse.ArgumentParser();ap.add_argument('wav',type=P);ap.add_argument('out',type=P)
 a=ap.parse_args()
 if a.out.exists() or not a.wav.is_file():raise SystemExit('Use an existing WAV and fresh output path')
 import io
 buf=io.BytesIO();im=Image.new('RGBA',(500,500));draw=ImageDraw.Draw(im)
 draw.ellipse((15,15,485,485),fill='#141417');draw.ellipse((60,60,440,440),outline='white',width=3)
 im.save(buf,format='PNG')
 fonts=dict(pop='Poppins-ExtraBold.ttf',viet='BeVietnamPro-ExtraBold.ttf',serif='Lora-Italic.ttf',label='SpaceGrotesk.ttf',sub='Manrope.ttf')
 plan=dict(series='MGV   /   05',frames=30,images=dict(test='data:image/png;base64,'+base64.b64encode(buf.getvalue()).decode()),fonts={k:url(S/'assets/v2/fonts'/v,'font/ttf') for k,v in fonts.items()},beats=[dict(f=0,title='MGV 5.0',kicker='Motion Video',subject='test',side=1,anchor=[540,900],size=660,move='push',layout='dial',light='day',marks10=[])],captions=[dict(at=0,end=30,words=[[0,'Dừng tay'],[12,'lại ngay!']])])
 start=time.monotonic()
 with sync_playwright() as pw:
  try:b=pw.chromium.launch(headless=True)
  except Exception:b=pw.chromium.launch(channel='chrome',headless=True)
  page=b.new_page();page.set_content('<canvas width="1080" height="1920"></canvas>')
  page.add_script_tag(path=str(S/'assets/press99.js'));page.evaluate('p=>window.init99(p)',plan)
  cmd=['ffmpeg','-v','error','-nostdin','-f','image2pipe','-vcodec','mjpeg','-framerate','30','-i','-','-i',str(a.wav),'-t','1','-c:v','libx264','-preset','veryfast','-profile:v','main','-pix_fmt','yuv420p','-c:a','aac','-ac','2',str(a.out)]
  with sp.Popen(cmd,stdin=sp.PIPE) as proc:
   for f in range(30):proc.stdin.write(base64.b64decode(page.evaluate('i=>frame99(i)',f)))
  b.close()
  if proc.returncode:raise RuntimeError('Encoder failed')
 streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(a.out)]))['streams']
 v=streams[0]
 assert v['width']==1080 and v['height']==1920 and v['nb_frames']=='30' and streams[1]['codec_name']=='aac'
 print('30 frames, 1080x1920 + AAC',round(time.monotonic()-start,2),'seconds')
if __name__=='__main__':main()
