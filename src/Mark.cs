using System;
using System.Windows;
using System.Windows.Interop;
using System.Windows.Media;
using System.Windows.Media.Imaging;
using System.Runtime.InteropServices;
class Mark {
 [StructLayout(LayoutKind.Sequential)]struct R{public int x,y,w,h;}
 [DllImport("user32.dll")]static extern bool IsWindow(IntPtr h);
 [DllImport("user32.dll")]static extern bool IsIconic(IntPtr h);
 [DllImport("user32.dll")]static extern IntPtr GetForegroundWindow();
 [DllImport("user32.dll")]static extern bool GetClientRect(IntPtr h,out R r);
 [DllImport("user32.dll")]static extern bool ClientToScreen(IntPtr h,ref R r);
 [DllImport("user32.dll")]static extern int GetWindowLong(IntPtr h,int n);
 [DllImport("user32.dll")]static extern int SetWindowLong(IntPtr h,int n,int v);
 [DllImport("user32.dll")]static extern bool SetWindowPos(IntPtr h,IntPtr z,int x,int y,int w,int a,int flags);
 [DllImport("user32.dll")]static extern bool ShowWindow(IntPtr h,int n);
 [STAThread]static void Main(string[] args){
 long handle;
 if(args.Length!=1||!long.TryParse(args[0],out handle))return;
 IntPtr parent=new IntPtr(handle);
 if(!IsWindow(parent))return;
 bool first;
 using(var mutex=new System.Threading.Mutex(true,"DragonChatMark"+parent,out first)){
 if(!first)return;
 var app=new Application();
 var img=new System.Windows.Controls.Image{Source=new BitmapImage(new Uri(System.IO.Path.Combine(AppDomain.CurrentDomain.BaseDirectory,"DragonMark.png"))),Stretch=Stretch.Uniform,Opacity=.18};
 var win=new Window{Title="DragonMark",WindowStyle=WindowStyle.None,AllowsTransparency=true,Background=Brushes.Transparent,ShowInTaskbar=false,ShowActivated=false,Focusable=false,ResizeMode=ResizeMode.NoResize,Content=img,Width=1,Height=1,Left=-10000,Top=-10000};
 var helper=new WindowInteropHelper(win);helper.Owner=parent;
 IntPtr h=helper.EnsureHandle();
 // Layered, click-through tool window. Never activate it over the chat.
 const int toolWindow=0x80, layered=0x80000, transparent=0x20, noActivate=0x8000000;
 SetWindowLong(h,-20,GetWindowLong(h,-20)|toolWindow|layered|transparent|noActivate);
 win.Show();
 var timer=new System.Windows.Threading.DispatcherTimer{Interval=TimeSpan.FromMilliseconds(80)};
 R old=new R();bool visible=false;
 timer.Tick+=delegate{
 if(!IsWindow(parent)){app.Shutdown();return;}
 R r;
 if(GetForegroundWindow()!=parent||IsIconic(parent)||!GetClientRect(parent,out r)||r.w<600||r.h<460||!ClientToScreen(parent,ref r)){
 ShowWindow(h,0);visible=false;return;
 }
 if(!visible||!r.Equals(old)){
 int w=Math.Min(400,r.w/4),a=Math.Min(450,r.h/2);
 SetWindowPos(h,IntPtr.Zero,r.x+r.w*647/1280-w/2,r.y+r.h*367/720-a/2,w,a,0x50);
 old=r;visible=true;
 }
 };
 timer.Start();app.Run();
 }
 }
}
