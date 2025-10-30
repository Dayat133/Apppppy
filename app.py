import requests
import os
import json
from urllib.parse import urlparse
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import threading
from PIL import Image, ImageDraw, ImageFilter
import webbrowser
import time
import random
from tkinter import font as tkFont

class NeonYatzxTools:
    def __init__(self, root):
        self.root = root
        self.root.title("🔥 YATZX TOOLS 🔥")
        self.root.geometry("900x700")
        self.root.configure(bg='#0a0a0a')
        
        # Set window icon (optional)
        try:
            self.root.iconbitmap(default='')  # Remove default icon
        except:
            pass
        
        # Configure style for neon theme
        self.setup_neon_style()
        self.setup_ui()
        
    def setup_neon_style(self):
        self.style = ttk.Style()
        
        # Configure colors
        self.colors = {
            'bg': '#0a0a0a',
            'fg': '#00ffff',
            'accent1': '#ff00ff',
            'accent2': '#00ff00',
            'accent3': '#ffff00',
            'dark_bg': '#111111',
            'darker_bg': '#050505'
        }
        
        # Create custom styles
        self.style.configure('Neon.TFrame', background=self.colors['bg'])
        self.style.configure('Neon.TLabel', 
                           background=self.colors['bg'],
                           foreground=self.colors['fg'],
                           font=('Arial', 10, 'bold'))
        
        self.style.configure('Neon.TButton',
                           background=self.colors['dark_bg'],
                           foreground=self.colors['fg'],
                           borderwidth=3,
                           relief='raised',
                           focuscolor='none')
        
        self.style.map('Neon.TButton',
                      background=[('active', self.colors['darker_bg']),
                                ('pressed', self.colors['accent1'])],
                      foreground=[('active', self.colors['accent2']),
                                ('pressed', self.colors['accent3'])])
        
        self.style.configure('Neon.TNotebook',
                           background=self.colors['bg'],
                           borderwidth=0)
        
        self.style.configure('Neon.TNotebook.Tab',
                           background=self.colors['dark_bg'],
                           foreground=self.colors['fg'],
                           padding=[20, 10],
                           font=('Arial', 9, 'bold'))
        
        self.style.map('Neon.TNotebook.Tab',
                      background=[('selected', self.colors['accent1']),
                                ('active', self.colors['accent2'])],
                      foreground=[('selected', '#000000'),
                                ('active', '#000000')])

    def create_animated_button(self, parent, text, command, color_scheme=1):
        """Create animated neon button"""
        colors = [
            ('#ff00ff', '#00ffff'),  # Pink-Cyan
            ('#00ff00', '#ffff00'),  # Green-Yellow
            ('#ffff00', '#ff00ff'),  # Yellow-Pink
            ('#00ffff', '#00ff00'),  # Cyan-Green
        ]
        
        color1, color2 = colors[color_scheme % len(colors)]
        
        btn_frame = tk.Frame(parent, bg=self.colors['bg'])
        btn = tk.Button(btn_frame,
                       text=text,
                       command=command,
                       font=('Arial', 10, 'bold'),
                       bg=self.colors['dark_bg'],
                       fg=color1,
                       activebackground=self.colors['darker_bg'],
                       activeforeground=color2,
                       borderwidth=3,
                       relief='raised',
                       cursor='hand2',
                       padx=20,
                       pady=10)
        btn.pack(pady=2)
        
        # Add glow effect
        self.add_button_animation(btn, color1, color2)
        return btn_frame

    def add_button_animation(self, button, color1, color2):
        """Add hover animation to button"""
        def on_enter(e):
            button.config(relief='sunken',
                         bg=self.colors['darker_bg'],
                         fg=color2)
            self.animate_glow(button, color1, color2)
            
        def on_leave(e):
            button.config(relief='raised',
                         bg=self.colors['dark_bg'],
                         fg=color1)
            button.config(borderwidth=3)
            
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)

    def animate_glow(self, widget, color1, color2):
        """Animate glow effect"""
        colors = [color1, color2, color1]
        delays = [100, 150, 100]
        
        def cycle_border(i=0):
            if i < len(colors):
                widget.config(highlightbackground=colors[i],
                            highlightcolor=colors[i],
                            highlightthickness=2)
                widget.after(delays[i], lambda: cycle_border(i+1))
            else:
                widget.config(highlightthickness=0)
                
        cycle_border()

    def create_title(self):
        """Create awesome neon title"""
        title_frame = tk.Frame(self.root, bg=self.colors['bg'])
        title_frame.pack(pady=20)
        
        # Main title with glow effect
        title_label = tk.Label(title_frame,
                              text="🔥 YATZX TOOLS 🔥",
                              font=('Courier New', 28, 'bold'),
                              fg='#ff00ff',
                              bg=self.colors['bg'],
                              padx=20,
                              pady=10)
        title_label.pack()
        
        # Subtitle
        subtitle_label = tk.Label(title_frame,
                                 text="POWERFUL MULTI-FUNCTION TOOLS",
                                 font=('Arial', 12, 'bold'),
                                 fg='#00ffff',
                                 bg=self.colors['bg'])
        subtitle_label.pack(pady=5)
        
        # Animated border for title
        self.animate_title_border(title_label)
        
        return title_frame

    def animate_title_border(self, title_label):
        """Animate title border colors"""
        colors = ['#ff00ff', '#00ffff', '#ffff00', '#00ff00']
        
        def cycle_color(i=0):
            color = colors[i % len(colors)]
            title_label.config(fg=color)
            self.root.after(2000, lambda: cycle_color(i+1))
            
        cycle_color()

    def setup_ui(self):
        # Create awesome title
        self.create_title()
        
        # Create notebook with neon style
        notebook = ttk.Notebook(self.root, style='Neon.TNotebook')
        
        # Create tabs
        tabs = {
            "🌐 HTML DOWNLOADER": self.setup_html_tab,
            "🎥 YOUTUBE DOWNLOADER": self.setup_youtube_tab,
            "👧 CHIBI MAKER": self.setup_chibi_tab,
            "🖼️ UNSPLASH SEARCH": self.setup_unsplash_tab,
            "⚡ ABOUT": self.setup_about_tab
        }
        
        for tab_name, tab_func in tabs.items():
            tab_frame = ttk.Frame(notebook, style='Neon.TFrame')
            notebook.add(tab_frame, text=tab_name)
            tab_func(tab_frame)
        
        notebook.pack(expand=True, fill='both', padx=20, pady=10)
        
        # Status bar
        self.setup_status_bar()

    def setup_html_tab(self, parent):
        # Title
        title = tk.Label(parent, 
                        text="📥 HTML DOWNLOADER", 
                        font=('Arial', 16, 'bold'),
                        fg='#00ffff',
                        bg=self.colors['bg'])
        title.pack(pady=15)
        
        # URL input
        url_frame = tk.Frame(parent, bg=self.colors['bg'])
        url_frame.pack(pady=10)
        
        tk.Label(url_frame, 
                text="Enter URL:", 
                font=('Arial', 10, 'bold'),
                fg='#ffff00',
                bg=self.colors['bg']).pack()
        
        self.html_url = tk.Entry(url_frame, 
                                width=60,
                                font=('Arial', 10),
                                bg=self.colors['dark_bg'],
                                fg='#ffffff',
                                insertbackground='#00ffff')
        self.html_url.pack(pady=5)
        self.html_url.insert(0, "https://")
        
        # Download button
        btn_frame = self.create_animated_button(parent, "🚀 DOWNLOAD HTML", self.download_html_thread, 0)
        btn_frame.pack(pady=15)
        
        # Results
        self.html_result = scrolledtext.ScrolledText(parent,
                                                   height=12,
                                                   width=80,
                                                   bg=self.colors['dark_bg'],
                                                   fg='#00ff00',
                                                   font=('Consolas', 9))
        self.html_result.pack(pady=10, padx=20, fill='both', expand=True)

    def setup_youtube_tab(self, parent):
        title = tk.Label(parent, 
                        text="🎬 YOUTUBE DOWNLOADER", 
                        font=('Arial', 16, 'bold'),
                        fg='#ff00ff',
                        bg=self.colors['bg'])
        title.pack(pady=15)
        
        # URL input
        url_frame = tk.Frame(parent, bg=self.colors['bg'])
        url_frame.pack(pady=10)
        
        tk.Label(url_frame, 
                text="YouTube URL:", 
                font=('Arial', 10, 'bold'),
                fg='#ffff00',
                bg=self.colors['bg']).pack()
        
        self.yt_url = tk.Entry(url_frame, 
                              width=60,
                              font=('Arial', 10),
                              bg=self.colors['dark_bg'],
                              fg='#ffffff',
                              insertbackground='#00ffff')
        self.yt_url.pack(pady=5)
        
        # Quality selection
        quality_frame = tk.Frame(parent, bg=self.colors['bg'])
        quality_frame.pack(pady=10)
        
        tk.Label(quality_frame, 
                text="Quality:", 
                font=('Arial', 10, 'bold'),
                fg='#00ffff',
                bg=self.colors['bg']).pack()
        
        self.quality_var = tk.StringVar(value="720p")
        quality_menu = ttk.Combobox(quality_frame, 
                                   textvariable=self.quality_var,
                                   values=["360p", "480p", "720p", "1080p"],
                                   state="readonly")
        quality_menu.pack(pady=5)
        
        # Download button
        btn_frame = self.create_animated_button(parent, "📥 DOWNLOAD VIDEO", self.download_youtube_thread, 1)
        btn_frame.pack(pady=15)
        
        # Results
        self.yt_result = scrolledtext.ScrolledText(parent,
                                                 height=12,
                                                 width=80,
                                                 bg=self.colors['dark_bg'],
                                                 fg='#00ff00',
                                                 font=('Consolas', 9))
        self.yt_result.pack(pady=10, padx=20, fill='both', expand=True)

    def setup_chibi_tab(self, parent):
        title = tk.Label(parent, 
                        text="🎀 CHIBI PHOTO MAKER", 
                        font=('Arial', 16, 'bold'),
                        fg='#ffff00',
                        bg=self.colors['bg'])
        title.pack(pady=15)
        
        # Image selection
        self.image_path_var = tk.StringVar()
        
        select_frame = tk.Frame(parent, bg=self.colors['bg'])
        select_frame.pack(pady=10)
        
        btn_frame = self.create_animated_button(select_frame, "🖼️ SELECT PHOTO", self.select_image, 2)
        btn_frame.pack()
        
        path_label = tk.Label(select_frame,
                             textvariable=self.image_path_var,
                             font=('Arial', 9),
                             fg='#00ffff',
                             bg=self.colors['bg'],
                             wraplength=400)
        path_label.pack(pady=5)
        
        # Create chibi button
        btn_frame = self.create_animated_button(parent, "✨ CREATE CHIBI", self.create_chibi_thread, 3)
        btn_frame.pack(pady=15)
        
        # Results
        self.chibi_result = scrolledtext.ScrolledText(parent,
                                                    height=12,
                                                    width=80,
                                                    bg=self.colors['dark_bg'],
                                                    fg='#00ff00',
                                                    font=('Consolas', 9))
        self.chibi_result.pack(pady=10, padx=20, fill='both', expand=True)

    def setup_unsplash_tab(self, parent):
        title = tk.Label(parent, 
                        text="🌅 UNSPLASH IMAGE SEARCH", 
                        font=('Arial', 16, 'bold'),
                        fg='#00ff00',
                        bg=self.colors['bg'])
        title.pack(pady=15)
        
        # Search input
        search_frame = tk.Frame(parent, bg=self.colors['bg'])
        search_frame.pack(pady=10)
        
        tk.Label(search_frame, 
                text="Search Keywords:", 
                font=('Arial', 10, 'bold'),
                fg='#ff00ff',
                bg=self.colors['bg']).pack()
        
        self.search_query = tk.Entry(search_frame, 
                                   width=50,
                                   font=('Arial', 10),
                                   bg=self.colors['dark_bg'],
                                   fg='#ffffff',
                                   insertbackground='#00ffff')
        self.search_query.pack(pady=5)
        self.search_query.insert(0, "nature landscape")
        
        # Options frame
        options_frame = tk.Frame(parent, bg=self.colors['bg'])
        options_frame.pack(pady=10)
        
        tk.Label(options_frame, 
                text="Results:", 
                font=('Arial', 9, 'bold'),
                fg='#ffff00',
                bg=self.colors['bg']).grid(row=0, column=0, padx=5)
        
        self.max_results = tk.Spinbox(options_frame, 
                                     from_=1, to=30, 
                                     width=5,
                                     bg=self.colors['dark_bg'],
                                     fg='#ffffff')
        self.max_results.delete(0, 'end')
        self.max_results.insert(0, "15")
        self.max_results.grid(row=0, column=1, padx=5)
        
        # Search button
        btn_frame = self.create_animated_button(parent, "🔍 SEARCH IMAGES", self.search_images_thread, 0)
        btn_frame.pack(pady=15)
        
        # Results
        self.search_result = scrolledtext.ScrolledText(parent,
                                                     height=15,
                                                     width=80,
                                                     bg=self.colors['dark_bg'],
                                                     fg='#00ff00',
                                                     font=('Consolas', 8))
        self.search_result.pack(pady=10, padx=20, fill='both', expand=True)

    def setup_about_tab(self, parent):
        title = tk.Label(parent, 
                        text="⚡ ABOUT YATZX TOOLS", 
                        font=('Arial', 18, 'bold'),
                        fg='#ff00ff',
                        bg=self.colors['bg'])
        title.pack(pady=20)
        
        about_text = """
🔥 YATZX TOOLS - MULTI-FUNCTION APPLICATION 🔥

🎯 FEATURES:
├─ 🌐 HTML Downloader
├─ 🎥 YouTube Video Downloader  
├─ 👧 Chibi Photo Maker
└─ 🌅 Unsplash Image Search

💻 TECHNOLOGIES:
├─ Python 3.x
├─ Tkinter GUI
├─ Unsplash API
├─ yt-dlp
└─ PIL (Python Imaging Library)

🚀 VERSION: 2.0 NEON EDITION

⭐ Created with ❤️ for the developer community

🔧 For support and updates, visit our GitHub repository
        """
        
        about_display = scrolledtext.ScrolledText(parent,
                                                height=15,
                                                width=70,
                                                bg=self.colors['dark_bg'],
                                                fg='#00ffff',
                                                font=('Consolas', 10, 'bold'),
                                                relief='flat')
        about_display.pack(pady=20, padx=20, fill='both', expand=True)
        about_display.insert('1.0', about_text)
        about_display.config(state='disabled')
        
        # Social buttons
        social_frame = tk.Frame(parent, bg=self.colors['bg'])
        social_frame.pack(pady=10)
        
        github_btn = self.create_animated_button(social_frame, "💻 GITHUB", lambda: webbrowser.open("https://github.com"), 1)
        github_btn.pack(side='left', padx=10)

    def setup_status_bar(self):
        status_frame = tk.Frame(self.root, bg=self.colors['darker_bg'])
        status_frame.pack(side='bottom', fill='x')
        
        self.status_var = tk.StringVar()
        self.status_var.set("🔥 YATZX TOOLS READY - Welcome to the ultimate toolset!")
        
        status_label = tk.Label(status_frame,
                               textvariable=self.status_var,
                               font=('Arial', 9, 'bold'),
                               fg='#00ff00',
                               bg=self.colors['darker_bg'],
                               anchor='w')
        status_label.pack(side='left', padx=10, pady=5)
        
        # Animated status
        self.animate_status()

    def animate_status(self):
        """Animate status messages"""
        messages = [
            "🔥 YATZX TOOLS READY - Welcome to the ultimate toolset!",
            "⚡ System Optimal - All functions operational!",
            "🎨 Neon Theme Active - Enjoy the visual experience!",
            "🚀 Ready for action - Choose your tool and begin!"
        ]
        
        def cycle_messages(i=0):
            self.status_var.set(messages[i % len(messages)])
            self.root.after(5000, lambda: cycle_messages(i+1))
            
        cycle_messages()

    # Threading methods for responsiveness
    def download_html_thread(self):
        threading.Thread(target=self.download_html_action, daemon=True).start()
    
    def download_youtube_thread(self):
        threading.Thread(target=self.download_youtube_action, daemon=True).start()
    
    def create_chibi_thread(self):
        threading.Thread(target=self.create_chibi_action, daemon=True).start()
    
    def search_images_thread(self):
        threading.Thread(target=self.search_images_action, daemon=True).start()

    # Placeholder methods for functionality
    def download_html_action(self):
        self.status_var.set("📥 Downloading HTML...")
        # Add your HTML download logic here
        time.sleep(1)  # Simulate work
        self.html_result.delete('1.0', tk.END)
        self.html_result.insert(tk.END, "✅ HTML Download feature ready!\n")
        self.status_var.set("✅ HTML download completed!")
    
    def download_youtube_action(self):
        self.status_var.set("🎥 Downloading YouTube video...")
        # Add your YouTube download logic here
        time.sleep(1)  # Simulate work
        self.yt_result.delete('1.0', tk.END)
        self.yt_result.insert(tk.END, "✅ YouTube Download feature ready!\n")
        self.status_var.set("✅ YouTube download completed!")
    
    def select_image(self):
        file_path = filedialog.askopenfilename(
        
