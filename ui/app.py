"""
Modern Multi-Platform Media Downloader — v2.0
Dark mode  •  Discord/YouTube aesthetic  •  Fluid micro-animations
Compatible with flet 0.86.x
"""

import flet as ft


# ─────────────────────────── Palette ───────────────────────────
BG           = "#121212"
CARD_DARK    = "#181818"
CARD_MID     = "#1E1E1E"
CARD_LITE    = "#252525"
BORDER       = "#333333"
BORDER_FAINT = "#2A2A2A"
RED          = "#CC0000"
RED_DARK     = "#B71C1C"
RED_GLOW     = "#55CC0000"
BLUE         = "#1E88E5"
WHITE        = "#FFFFFF"
WHITE_70     = "#B0B0B0"
WHITE_40     = "#666666"


# ─────────────────────────── Helpers ───────────────────────────

def _pad(left=0, top=0, right=0, bottom=0) -> ft.Padding:
    """ft.Padding shorthand — symmetric helpers built inline."""
    return ft.Padding(left=left, top=top, right=right, bottom=bottom)


def _border_all(width: float, color: str) -> ft.Border:
    s = ft.BorderSide(width, color)
    return ft.Border(left=s, top=s, right=s, bottom=s)


def _border_bottom(width: float, color: str) -> ft.Border:
    s = ft.BorderSide(width, color)
    return ft.Border(bottom=s)


def _border_right(width: float, color: str) -> ft.Border:
    s = ft.BorderSide(width, color)
    return ft.Border(right=s)


def _radius(tl=0, tr=0, bl=0, br=0) -> ft.BorderRadius:
    return ft.BorderRadius(top_left=tl, top_right=tr, bottom_left=bl, bottom_right=br)


def _label(text: str, size: int = 12, color: str = WHITE_70,
           bold: bool = False) -> ft.Text:
    return ft.Text(
        text,
        size=size,
        color=color,
        weight=ft.FontWeight.BOLD if bold else ft.FontWeight.NORMAL,
        no_wrap=False,
    )


def _divider_widget() -> ft.Container:
    return ft.Container(height=1, bgcolor=BORDER_FAINT, expand=True)


def _chip(label: str, color: str = RED) -> ft.Container:
    """Small pill badge."""
    return ft.Container(
        content=ft.Text(label, size=10, color=WHITE, weight=ft.FontWeight.W_600),
        bgcolor=color,
        border_radius=20,
        padding=_pad(8, 3, 8, 3),
    )


def _icon_btn(icon, on_click, color: str = WHITE, tooltip: str = "") -> ft.IconButton:
    return ft.IconButton(
        icon=icon,
        icon_color=color,
        icon_size=20,
        tooltip=tooltip,
        on_click=on_click,
    )


# ─────────────────────── Sidebar history tile ──────────────────
def _history_tile(title: str, meta: str) -> ft.Container:
    return ft.Container(
        content=ft.Row(
            [
                ft.Container(
                    width=3,
                    height=36,
                    bgcolor=RED,
                    border_radius=4,
                ),
                ft.Column(
                    [
                        ft.Text(
                            title,
                            size=12,
                            color=WHITE,
                            weight=ft.FontWeight.W_500,
                            overflow=ft.TextOverflow.ELLIPSIS,
                        ),
                        ft.Text(meta, size=10, color=WHITE_70),
                    ],
                    spacing=2,
                    tight=True,
                    expand=True,
                ),
            ],
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=_pad(8, 10, 8, 10),
        border_radius=8,
        bgcolor=CARD_LITE,
        ink=True,
    )


# ─────────────────────── Styled Dropdown ───────────────────────
def _styled_dropdown(label: str, options: list[str], width: int = 175) -> ft.Dropdown:
    return ft.Dropdown(
        label=label,
        label_style=ft.TextStyle(color=WHITE_70, size=11),
        options=[ft.dropdown.Option(o) for o in options],
        width=width,
        text_size=12,
        color=WHITE,
        bgcolor=CARD_DARK,
        border_color=BORDER,
        focused_border_color=BLUE,
        border_radius=10,
        content_padding=_pad(10, 8, 10, 8),
    )


# ─────────────────────── Main Application ──────────────────────
def create_app_ui(page: ft.Page):
    page.title = "YT & Media Downloader"
    page.window.width   = 580
    page.window.height  = 880
    page.window.min_width  = 480
    page.window.min_height = 720
    page.bgcolor = BG
    page.padding = 0

    # ── Mutable state ──────────────────────────────────────
    sidebar_open = False
    options_open = False

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  Options Panel (hidden initially)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    format_dd  = _styled_dropdown("Format", ["MP4 (Video)", "WebM (Video)", "MP3 (Ses)"])
    quality_dd = _styled_dropdown("Kalite",  ["En Yüksek (Max)", "1080p", "720p"])

    video_only_cb = ft.Checkbox(
        label="Sadece Görüntü İndir  (Ses Hariç)",
        label_style=ft.TextStyle(color=WHITE_70, size=12),
        fill_color={
            ft.ControlState.SELECTED: RED,
            ft.ControlState.DEFAULT:  WHITE_40,
        },
        check_color=WHITE,
    )

    # Start button — implemented as Container for custom styling
    start_btn_text = ft.Text(
        "İşlemi Başlat",
        size=14,
        weight=ft.FontWeight.BOLD,
        color=WHITE,
        text_align=ft.TextAlign.CENTER,
    )

    def _start_hover(e):
        start_btn.bgcolor = "#E53935" if e.data == "true" else RED
        page.update()

    start_btn = ft.Container(
        content=ft.Row(
            [
                ft.Icon(ft.Icons.DOWNLOAD_FOR_OFFLINE_ROUNDED, color=WHITE, size=18),
                start_btn_text,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
        ),
        bgcolor=RED,
        border_radius=10,
        padding=_pad(0, 13, 0, 13),
        expand=True,
        ink=True,
        on_hover=_start_hover,
        on_click=lambda _: None,  # attach download logic here
        shadow=ft.BoxShadow(
            blur_radius=20,
            spread_radius=0,
            color=RED_GLOW,
            offset=ft.Offset(0, 6),
        ),
    )

    options_body = ft.Container(
        bgcolor=CARD_MID,
        border_radius=_radius(bl=12, br=12),
        border=_border_all(1, BORDER_FAINT),
        padding=_pad(16, 16, 16, 16),
        animate=ft.Animation(350, ft.AnimationCurve.EASE_OUT),
        animate_opacity=ft.Animation(300, ft.AnimationCurve.EASE_IN_OUT),
        height=0,
        opacity=0,
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Icon(ft.Icons.TUNE_ROUNDED, color=BLUE, size=16),
                        _label("İndirme Formatı ve Kalitesi",
                               size=13, color=WHITE, bold=True),
                    ],
                    spacing=8,
                ),
                ft.Container(height=4),
                ft.Row(
                    [format_dd, quality_dd],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    spacing=10,
                ),
                ft.Container(height=4),
                video_only_cb,
                ft.Container(height=8),
                ft.Row([start_btn]),
            ],
            spacing=8,
        ),
    )

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  Toggle options
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    chevron_icon = ft.Icon(
        ft.Icons.KEYBOARD_ARROW_DOWN_ROUNDED, color=WHITE, size=18
    )

    def toggle_options(e):
        nonlocal options_open
        options_open = not options_open
        if options_open:
            options_body.height  = 230
            options_body.opacity = 1
            video_card.height    = 560
            chevron_icon.name    = ft.Icons.KEYBOARD_ARROW_UP_ROUNDED
        else:
            options_body.height  = 0
            options_body.opacity = 0
            video_card.height    = 330
            chevron_icon.name    = ft.Icons.KEYBOARD_ARROW_DOWN_ROUNDED
        page.update()

    options_toggle_btn = ft.Container(
        content=ft.Row(
            [
                ft.Icon(ft.Icons.DOWNLOAD_ROUNDED, color=WHITE, size=16),
                ft.Text(
                    "İndirme Seçenekleri",
                    size=13,
                    color=WHITE,
                    weight=ft.FontWeight.W_600,
                ),
                ft.Container(expand=True),
                chevron_icon,
            ],
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor=BLUE,
        border_radius=10,
        padding=_pad(14, 11, 14, 11),
        ink=True,
        on_click=toggle_options,
    )

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  Video Preview Card
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    thumbnail_area = ft.Container(
        height=180,
        bgcolor="#0D0D0D",
        border_radius=10,
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        content=ft.Stack(
            [
                # Gradient vignette
                ft.Container(
                    expand=True,
                    gradient=ft.LinearGradient(
                        begin=ft.Alignment.TOP_CENTER,
                        end=ft.Alignment.BOTTOM_CENTER,
                        colors=["#00000000", "#99000000"],
                    ),
                ),
                # Centered play icon with glow
                ft.Container(
                    alignment=ft.Alignment.CENTER,
                    expand=True,
                    content=ft.Container(
                        content=ft.Icon(
                            ft.Icons.PLAY_CIRCLE_FILLED_ROUNDED,
                            size=58,
                            color=RED,
                        ),
                        shadow=ft.BoxShadow(
                            blur_radius=30,
                            color="#88CC0000",
                            offset=ft.Offset(0, 0),
                        ),
                    ),
                ),
                # Duration badge — bottom right
                ft.Container(
                    alignment=ft.Alignment.BOTTOM_RIGHT,
                    expand=True,
                    padding=_pad(0, 0, 8, 8),
                    content=ft.Container(
                        bgcolor="#CC000000",
                        border_radius=5,
                        padding=_pad(7, 3, 7, 3),
                        content=ft.Text(
                            "04:20",
                            color=WHITE,
                            size=10,
                            weight=ft.FontWeight.BOLD,
                        ),
                    ),
                ),
            ],
            expand=True,
        ),
    )

    video_card = ft.Container(
        width=460,
        height=0,
        opacity=0,
        animate=ft.Animation(400, ft.AnimationCurve.EASE_OUT),
        animate_opacity=ft.Animation(350, ft.AnimationCurve.EASE_IN_OUT),
        bgcolor=CARD_DARK,
        border_radius=16,
        border=_border_all(1, BORDER),
        padding=_pad(16, 16, 16, 16),
        shadow=ft.BoxShadow(
            blur_radius=40,
            spread_radius=0,
            color="#33000000",
            offset=ft.Offset(0, 8),
        ),
        content=ft.Column(
            [
                thumbnail_area,
                ft.Container(height=2),
                _label(
                    "Örnek Video Başlığı — Modern Media Player",
                    size=15, color=WHITE, bold=True,
                ),
                ft.Row(
                    [
                        ft.Row(
                            [
                                ft.Icon(ft.Icons.PERSON_ROUNDED, size=13, color=WHITE_70),
                                _label("Örnek Kanal", size=11),
                            ],
                            spacing=4,
                        ),
                        _chip("YouTube", RED),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Container(height=4),
                options_toggle_btn,
                options_body,   # expands below toggle button
            ],
            spacing=10,
            tight=True,
        ),
    )

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  URL Input Row
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    def show_preview(e):
        if url_input.value and url_input.value.strip():
            video_card.height  = 330
            video_card.opacity = 1
            page.update()

    url_input = ft.TextField(
        hint_text="Video Linkini Yapıştırın...",
        hint_style=ft.TextStyle(color=WHITE_40, size=13),
        width=370,
        height=52,
        border_radius=12,
        border_color=BORDER,
        focused_border_color=BLUE,
        color=WHITE,
        bgcolor=CARD_MID,
        text_size=13,
        cursor_color=WHITE,
        content_padding=_pad(16, 14, 16, 14),
        on_submit=show_preview,
    )

    def _analyse_hover(e):
        analyse_btn.bgcolor = "#E53935" if e.data == "true" else RED
        page.update()

    analyse_btn = ft.Container(
        content=ft.Row(
            [
                ft.Icon(ft.Icons.SEARCH_ROUNDED, color=WHITE, size=16),
                ft.Text("Analiz Et", size=13, color=WHITE, weight=ft.FontWeight.W_600),
            ],
            spacing=6,
            tight=True,
        ),
        bgcolor=RED,
        border_radius=10,
        padding=_pad(14, 14, 14, 14),
        ink=True,
        on_click=show_preview,
        on_hover=_analyse_hover,
    )

    url_row = ft.Row(
        [url_input, analyse_btn],
        spacing=10,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  Sidebar (History Drawer)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    _history_items = [
        ("Lofi Hip Hop Radio - Beats to Relax", "MP4 • 1080p"),
        ("Python Tutorial Full Course 2024",     "MP3 • 320kbps"),
        ("Aesthetic Sunset Timelapse 4K",        "MP4 • 2160p"),
        ("How to Build a Rocket - SpaceX",       "MP4 • 720p"),
        ("BLACKPINK - Pink Venom MV",            "WebM • 1080p"),
        ("The Dark Knight - Official Trailer",   "MP4 • 480p"),
    ]

    history_list_col = ft.Column(
        [_history_tile(t, m) for t, m in _history_items],
        spacing=6,
    )

    def toggle_sidebar(e):
        nonlocal sidebar_open
        sidebar_open = not sidebar_open
        if sidebar_open:
            sidebar.width   = 270
            sidebar.padding = _pad(16, 16, 16, 16)
        else:
            sidebar.width   = 0
            sidebar.padding = 0
        page.update()

    sidebar = ft.Container(
        width=0,
        bgcolor="#1A1A1A",
        animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
        padding=0,
        border=_border_right(1, BORDER),
        shadow=ft.BoxShadow(
            blur_radius=30,
            color="#55000000",
            offset=ft.Offset(4, 0),
        ),
        expand=True,   # fills full height inside the Stack
        content=ft.Column(
            [
                # Header
                ft.Row(
                    [
                        ft.Row(
                            [
                                ft.Icon(ft.Icons.HISTORY_ROUNDED, color=RED, size=18),
                                ft.Text(
                                    "Geçmiş İndirmeler",
                                    color=WHITE,
                                    weight=ft.FontWeight.BOLD,
                                    size=15,
                                ),
                            ],
                            spacing=8,
                        ),
                        _icon_btn(
                            ft.Icons.CLOSE_ROUNDED,
                            on_click=lambda _: toggle_sidebar(None),
                            tooltip="Kapat",
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                _divider_widget(),
                # Scrollable list
                ft.ListView(
                    controls=[history_list_col],
                    expand=True,
                    padding=_pad(0, 4, 0, 4),
                ),
                _divider_widget(),
                # Clear history footer
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Icon(ft.Icons.DELETE_SWEEP_ROUNDED, color=WHITE_70, size=16),
                            ft.Text("Geçmişi Temizle", size=12, color=WHITE_70),
                        ],
                        spacing=6,
                    ),
                    padding=_pad(4, 8, 4, 8),
                    ink=True,
                    border_radius=8,
                    on_click=lambda _: None,
                ),
            ],
            spacing=12,
            expand=True,
        ),
    )

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  Top Bar
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    top_bar = ft.Container(
        content=ft.Row(
            [
                _icon_btn(ft.Icons.MENU_ROUNDED, on_click=toggle_sidebar, tooltip="Geçmiş"),
                ft.Container(width=4),
                ft.Row(
                    [
                        ft.Icon(
                            ft.Icons.PLAY_CIRCLE_FILLED_ROUNDED,
                            color=RED,
                            size=22,
                        ),
                        ft.Text(
                            "YT & Media Downloader",
                            size=17,
                            weight=ft.FontWeight.BOLD,
                            color=WHITE,
                        ),
                    ],
                    spacing=8,
                    tight=True,
                ),
                ft.Container(expand=True),
                ft.Container(
                    content=ft.Text("v2.0", size=10, color=WHITE_40),
                    padding=_pad(7, 3, 7, 3),
                    bgcolor=CARD_MID,
                    border_radius=20,
                    border=_border_all(1, BORDER_FAINT),
                ),
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=_pad(18, 12, 18, 12),
        bgcolor=CARD_DARK,
        border=_border_bottom(1, BORDER_FAINT),
    )

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  Platform badges row (decorative)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    platform_row = ft.Row(
        [
            _chip("YouTube",   "#CC0000"),
            _chip("Instagram", "#C13584"),
            _chip("TikTok",    "#010101"),
            _chip("Twitter",   "#1DA1F2"),
            _chip("Facebook",  "#1877F2"),
            _chip("Twitch",    "#9146FF"),
        ],
        spacing=6,
        wrap=True,
    )

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  Scrollable body
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    main_body = ft.Column(
        [
            ft.Container(height=24),
            # Platform badges
            ft.Container(
                content=ft.Column(
                    [
                        _label("Desteklenen Platformlar", size=11, color=WHITE_40),
                        ft.Container(height=6),
                        platform_row,
                    ],
                    spacing=0,
                ),
                width=460,
            ),
            ft.Container(height=20),
            # URL input
            url_row,
            ft.Container(height=16),
            # Video card (animated, initially invisible)
            video_card,
            ft.Container(height=40),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  Root Layout — Stack for sidebar overlay
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    main_layout = ft.Column(
        [
            top_bar,
            main_body,
        ],
        spacing=0,
        expand=True,
    )

    page.add(
        ft.Stack(
            [
                main_layout,   # layer 0 — fixed, centered content
                sidebar,       # layer 1 — overlay drawer (left=0, top=0 by default)
            ],
            expand=True,
        )
    )


# ─────────────────────────── Entry Point ───────────────────────
def main(page: ft.Page):
    create_app_ui(page)


if __name__ == "__main__":
    ft.run(target=main)
