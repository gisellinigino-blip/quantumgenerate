{
  "meta": {
    "product": "Piattaforma Trading IA + Multi-validazione segnali",
    "style_name": "Terminale Quant Moderno (Bloomberg-meets-SaaS)",
    "principles": [
      "Data-dense ma leggibile: gerarchia tipografica forte, spaziatura generosa tra blocchi",
      "Dark professionale senza trasparenze: superfici solide, bordi sottili, ombre controllate",
      "Semantica colore rigorosa (BUY/SELL/NEUTRAL) + pattern/icone per accessibilità",
      "Micro-interazioni rapide (120–180ms) per feedback immediato, senza animazioni invadenti",
      "Italian-first microcopy; bilingue solo dove serve (es. ticker, timeframe)"
    ],
    "tech_constraints": {
      "frontend": "React (.js), Tailwind, shadcn/ui",
      "charts": ["lightweight-charts (candlestick)", "recharts (equity curve/metrics)"]
    }
  },

  "design_tokens": {
    "css_custom_properties": {
      "notes": "Impostare questi token in /frontend/src/index.css dentro @layer base :root e .dark. L'app deve usare .dark come default.",
      "root_dark": {
        "--background": "220 18% 6%",
        "--foreground": "210 20% 96%",

        "--card": "220 18% 9%",
        "--card-foreground": "210 20% 96%",

        "--popover": "220 18% 9%",
        "--popover-foreground": "210 20% 96%",

        "--primary": "190 85% 52%",
        "--primary-foreground": "220 18% 8%",

        "--secondary": "220 14% 14%",
        "--secondary-foreground": "210 20% 96%",

        "--muted": "220 14% 14%",
        "--muted-foreground": "215 14% 70%",

        "--accent": "220 14% 14%",
        "--accent-foreground": "210 20% 96%",

        "--destructive": "350 78% 52%",
        "--destructive-foreground": "210 20% 96%",

        "--border": "220 14% 18%",
        "--input": "220 14% 18%",
        "--ring": "190 85% 52%",

        "--radius": "0.75rem",

        "--chart-1": "190 85% 52%",
        "--chart-2": "142 62% 45%",
        "--chart-3": "38 92% 56%",
        "--chart-4": "350 78% 52%",
        "--chart-5": "210 12% 72%",

        "--shadow-color": "220 40% 2%",
        "--shadow-elev-1": "0 1px 0 hsl(var(--border) / 0.7), 0 10px 30px hsl(var(--shadow-color) / 0.35)",
        "--shadow-elev-2": "0 1px 0 hsl(var(--border) / 0.7), 0 18px 50px hsl(var(--shadow-color) / 0.45)",

        "--signal-buy": "142 62% 45%",
        "--signal-sell": "350 78% 52%",
        "--signal-neutral": "38 92% 56%",
        "--signal-unknown": "215 10% 60%",

        "--focus": "190 85% 52%",
        "--selection": "190 85% 52%"
      },
      "optional_light": {
        "notes": "Non prioritario. Se serve, mantenere la stessa semantica colori e aumentare contrasto su testo e bordi."
      }
    },

    "palette": {
      "backgrounds": {
        "app_bg": "hsl(220 18% 6%) #0B0F14",
        "surface_1": "hsl(220 18% 9%) #111824",
        "surface_2": "hsl(220 14% 14%) #1A2230",
        "surface_3": "hsl(220 14% 18%) #222C3B"
      },
      "text": {
        "primary": "hsl(210 20% 96%) #F2F5FA",
        "secondary": "hsl(215 14% 70%) #AEB8C7",
        "tertiary": "hsl(215 10% 60%) #8E99AB",
        "disabled": "hsl(220 8% 45%) #6E7787"
      },
      "brand_accents": {
        "aqua_primary": "hsl(190 85% 52%) #22C7D6",
        "lime_support": "hsl(142 62% 45%) #34C26A",
        "amber_warning": "hsl(38 92% 56%) #F6B73C",
        "red_risk": "hsl(350 78% 52%) #E23B6B"
      },
      "borders_dividers": {
        "hairline": "hsl(220 14% 18%) #222C3B",
        "strong": "hsl(220 14% 24%) #2B374A"
      },
      "gradient_policy": {
        "allowed": [
          "Solo come overlay decorativo in hero/header (max 20% viewport)",
          "Solo su aree grandi (>= 100px) e non su contenuti testuali densi"
        ],
        "recommended_gradients": [
          {
            "name": "Aqua-to-Deep",
            "css": "radial-gradient(900px circle at 20% 10%, hsl(190 85% 52% / 0.18), transparent 55%), radial-gradient(700px circle at 80% 0%, hsl(142 62% 45% / 0.10), transparent 60%)",
            "usage": "Solo header top (es. /dashboard) come decorazione dietro al titolo"
          }
        ],
        "prohibited": [
          "blue-500 to purple-600",
          "purple-500 to pink-500",
          "green-500 to blue-500",
          "red to pink",
          "qualsiasi gradiente saturo scuro che riduce leggibilità"
        ]
      }
    },

    "typography": {
      "font_pairing": {
        "display": {
          "name": "Space Grotesk",
          "google_fonts": "https://fonts.google.com/specimen/Space+Grotesk",
          "usage": "Titoli pagina, numeri chiave (KPI), intestazioni pannelli"
        },
        "body": {
          "name": "Inter",
          "google_fonts": "https://fonts.google.com/specimen/Inter",
          "usage": "UI copy, tabelle, form, microcopy"
        },
        "mono": {
          "name": "IBM Plex Mono",
          "google_fonts": "https://fonts.google.com/specimen/IBM+Plex+Mono",
          "usage": "Ticker, timeframe, valori OHLC, JSON strategy preview"
        }
      },
      "scale_tailwind": {
        "h1": "text-4xl sm:text-5xl lg:text-6xl font-semibold tracking-tight",
        "h2": "text-base md:text-lg font-medium text-muted-foreground",
        "panel_title": "text-sm font-semibold tracking-wide",
        "body": "text-sm md:text-base",
        "small": "text-xs text-muted-foreground",
        "numeric": "font-mono tabular-nums"
      },
      "italian_microcopy_tone": {
        "voice": "professionale, sintetica, orientata all'azione",
        "examples": {
          "confidence": "Confidenza",
          "signal": "Segnale",
          "backtest": "Backtest",
          "strategy": "Strategia",
          "run": "Esegui",
          "save": "Salva",
          "provider": "Provider IA",
          "model": "Modello"
        }
      }
    },

    "spacing_grid": {
      "layout": {
        "page_padding": "px-4 sm:px-6 lg:px-8",
        "max_width": "max-w-[1400px]",
        "section_gap": "gap-6 lg:gap-8",
        "panel_gap": "gap-3"
      },
      "density_modes": {
        "compact": "py-2 px-3 text-xs",
        "comfortable": "py-2.5 px-4 text-sm"
      }
    },

    "radius_elevation": {
      "radius": {
        "card": "rounded-xl",
        "control": "rounded-lg",
        "pill": "rounded-full"
      },
      "elevation": {
        "card": "shadow-[var(--shadow-elev-1)]",
        "popover": "shadow-[var(--shadow-elev-2)]"
      }
    }
  },

  "signal_system": {
    "semantic_rules": {
      "buy": {
        "label": "BUY",
        "it": "Compra",
        "color": "hsl(var(--signal-buy))",
        "icon": "lucide-react ArrowUpRight",
        "badge": "bg-[hsl(var(--signal-buy)/0.14)] text-[hsl(var(--signal-buy))] border-[hsl(var(--signal-buy)/0.25)]"
      },
      "sell": {
        "label": "SELL",
        "it": "Vendi",
        "color": "hsl(var(--signal-sell))",
        "icon": "lucide-react ArrowDownRight",
        "badge": "bg-[hsl(var(--signal-sell)/0.14)] text-[hsl(var(--signal-sell))] border-[hsl(var(--signal-sell)/0.25)]"
      },
      "neutral": {
        "label": "NEUTRAL",
        "it": "Neutrale",
        "color": "hsl(var(--signal-neutral))",
        "icon": "lucide-react Minus",
        "badge": "bg-[hsl(var(--signal-neutral)/0.14)] text-[hsl(var(--signal-neutral))] border-[hsl(var(--signal-neutral)/0.25)]"
      },
      "unknown": {
        "label": "N/A",
        "it": "Non disponibile",
        "color": "hsl(var(--signal-unknown))",
        "icon": "lucide-react HelpCircle",
        "badge": "bg-[hsl(var(--signal-unknown)/0.12)] text-[hsl(var(--signal-unknown))] border-[hsl(var(--signal-unknown)/0.22)]"
      }
    },
    "confidence": {
      "display": "percentuale + gauge radiale",
      "thresholds": {
        "low": "0–49%",
        "medium": "50–69%",
        "high": "70–100%"
      },
      "color_mapping": {
        "low": "text-muted-foreground",
        "medium": "text-[hsl(var(--signal-neutral))]",
        "high": "text-[hsl(var(--signal-buy))]"
      }
    },
    "color_blind_support": {
      "rule": "Non affidarsi solo al colore: sempre icona + label testuale + pattern (es. bordo tratteggiato per NEUTRAL opzionale)."
    }
  },

  "layout_patterns": {
    "global_shell": {
      "header": {
        "height": "h-14",
        "content": [
          "Logo/brand a sinistra",
          "Ricerca simbolo (Command) al centro",
          "Provider/Model switcher a destra (persistente)",
          "User menu"
        ],
        "tailwind": "sticky top-0 z-50 bg-[hsl(var(--background))] border-b border-border",
        "micro_interactions": [
          "Header shadow appare solo quando scroll > 8px (transition-shadow 150ms)",
          "Search opens Command palette with ⌘K hint"
        ]
      },
      "sidebar": {
        "behavior": "Collassabile (Sheet su mobile, Resizable su desktop)",
        "nav": ["Dashboard", "Asset", "Strategie", "Builder", "IA", "Backtest", "Avvisi"],
        "tailwind": "bg-[hsl(var(--card))] border-r border-border"
      },
      "content": {
        "grid": "Desktop: 12-col; Mobile: 1-col",
        "max_width": "max-w-[1400px] mx-auto",
        "padding": "px-4 sm:px-6 lg:px-8 py-6"
      }
    },

    "pages": {
      "/dashboard": {
        "structure": [
          "Row 1: Titolo + filtri (mercato, timeframe) + refresh",
          "Row 2: Watchlist (sinistra) + Market Overview (destra) in bento",
          "Row 3: Latest Signals feed + mini chart sparklines"
        ],
        "recommended_grid": "lg:grid-cols-12 gap-6; watchlist col-span-4, overview col-span-8"
      },
      "/asset/:symbol": {
        "structure": [
          "Top: Symbol header (EURUSD) + price + change + signal badge + confidenza",
          "Main: Candlestick chart (8/12) + Consensus panel (4/12)",
          "Below: Oscillators tabs (RSI/MACD/Stoch/ADX) + Indicator settings",
          "Bottom: Recent signals + notes"
        ]
      },
      "/strategies": {
        "structure": [
          "Toolbar: search + tag filters + 'Nuova strategia'",
          "List: cards or table (prefer table) with actions (Esegui, Modifica, Elimina)"
        ]
      },
      "/strategies/builder": {
        "structure": [
          "Left: Indicator toggles + weights sliders + thresholds",
          "Right: Live consensus preview + explanation + save",
          "Bottom: Validation rules summary (JSON-ish)"
        ],
        "interaction": "Ogni slider aggiorna score in 120ms con debounce 80–120ms"
      },
      "/strategies/ai": {
        "structure": [
          "Top: Provider/Model dropdown + temperature/strictness",
          "Prompt area + examples chips",
          "Right: Generated JSON preview (monospace) + validate + save",
          "History: last generations"
        ]
      },
      "/backtest": {
        "structure": [
          "Configurator card (asset, timeframe, date range, strategy)",
          "Results: KPI cards + equity curve + drawdown mini + trades table"
        ]
      },
      "/alerts": {
        "structure": [
          "Create alert modal (Dialog)",
          "Alerts table + status badges",
          "Notification feed (ScrollArea)"
        ]
      }
    }
  },

  "components": {
    "component_path": {
      "shadcn_primary": {
        "Button": "/app/frontend/src/components/ui/button.jsx",
        "Badge": "/app/frontend/src/components/ui/badge.jsx",
        "Card": "/app/frontend/src/components/ui/card.jsx",
        "Table": "/app/frontend/src/components/ui/table.jsx",
        "Tabs": "/app/frontend/src/components/ui/tabs.jsx",
        "Select": "/app/frontend/src/components/ui/select.jsx",
        "DropdownMenu": "/app/frontend/src/components/ui/dropdown-menu.jsx",
        "Command": "/app/frontend/src/components/ui/command.jsx",
        "Dialog": "/app/frontend/src/components/ui/dialog.jsx",
        "Sheet": "/app/frontend/src/components/ui/sheet.jsx",
        "ScrollArea": "/app/frontend/src/components/ui/scroll-area.jsx",
        "Skeleton": "/app/frontend/src/components/ui/skeleton.jsx",
        "Slider": "/app/frontend/src/components/ui/slider.jsx",
        "Switch": "/app/frontend/src/components/ui/switch.jsx",
        "Progress": "/app/frontend/src/components/ui/progress.jsx",
        "Calendar": "/app/frontend/src/components/ui/calendar.jsx",
        "Sonner": "/app/frontend/src/components/ui/sonner.jsx"
      }
    },

    "styling_recipes": {
      "cards": {
        "base": "bg-card text-card-foreground border border-border rounded-xl shadow-[var(--shadow-elev-1)]",
        "header": "flex items-start justify-between gap-3 p-4 border-b border-border",
        "content": "p-4",
        "dense": "p-3",
        "title": "text-sm font-semibold tracking-wide",
        "subtitle": "text-xs text-muted-foreground"
      },
      "buttons": {
        "primary": "bg-[hsl(var(--primary))] text-[hsl(var(--primary-foreground))] hover:bg-[hsl(var(--primary)/0.92)] focus-visible:ring-2 focus-visible:ring-[hsl(var(--ring))]",
        "secondary": "bg-secondary text-secondary-foreground hover:bg-[hsl(var(--secondary)/0.85)]",
        "ghost": "hover:bg-[hsl(var(--accent))]",
        "destructive": "bg-[hsl(var(--destructive))] text-[hsl(var(--destructive-foreground))] hover:bg-[hsl(var(--destructive)/0.92)]",
        "motion": "transition-colors duration-150",
        "press": "active:scale-[0.98] transition-transform duration-150"
      },
      "inputs": {
        "base": "bg-[hsl(var(--card))] border border-input text-foreground placeholder:text-muted-foreground focus-visible:ring-2 focus-visible:ring-[hsl(var(--ring))]",
        "mono": "font-mono"
      },
      "tables": {
        "container": "rounded-xl border border-border overflow-hidden",
        "header": "bg-[hsl(var(--secondary))]",
        "row": "hover:bg-[hsl(var(--accent))]",
        "cell": "py-3",
        "numeric": "font-mono tabular-nums",
        "sticky_first_col": "sticky left-0 bg-[hsl(var(--background))]"
      },
      "badges": {
        "base": "border px-2.5 py-1 text-xs font-semibold tracking-wide",
        "buy": "bg-[hsl(var(--signal-buy)/0.14)] text-[hsl(var(--signal-buy))] border-[hsl(var(--signal-buy)/0.25)]",
        "sell": "bg-[hsl(var(--signal-sell)/0.14)] text-[hsl(var(--signal-sell))] border-[hsl(var(--signal-sell)/0.25)]",
        "neutral": "bg-[hsl(var(--signal-neutral)/0.14)] text-[hsl(var(--signal-neutral))] border-[hsl(var(--signal-neutral)/0.25)]"
      },
      "gauge_radial": {
        "approach": "SVG circle progress (custom) oppure Progress shadcn + wrapper. Preferire SVG per radiale.",
        "tailwind_wrapper": "relative grid place-items-center size-20 rounded-full bg-[hsl(var(--secondary))] border border-border",
        "center_text": "text-sm font-mono tabular-nums"
      }
    },

    "data_testid_rules": {
      "convention": "kebab-case, descrive il ruolo",
      "must_apply_to": [
        "bottoni (es. salva, esegui, refresh)",
        "input/select/slider/switch",
        "righe watchlist cliccabili",
        "badge segnale e confidenza",
        "provider/model switcher",
        "error banners e empty states",
        "tabs e menu items"
      ],
      "examples": [
        "data-testid=\"header-provider-select\"",
        "data-testid=\"ai-generator-submit-button\"",
        "data-testid=\"watchlist-row-eurusd\"",
        "data-testid=\"consensus-confidence-gauge\"",
        "data-testid=\"backtest-run-button\"",
        "data-testid=\"alerts-create-dialog-open\""
      ]
    }
  },

  "charts": {
    "lightweight_charts": {
      "candles": {
        "upColor": "#34C26A",
        "downColor": "#E23B6B",
        "wickUpColor": "#34C26A",
        "wickDownColor": "#E23B6B",
        "borderVisible": false,
        "priceLineVisible": true
      },
      "grid": {
        "vertLines": "hsl(220 14% 18% / 0.7)",
        "horzLines": "hsl(220 14% 18% / 0.7)"
      },
      "crosshair": {
        "mode": "Magnet",
        "color": "hsl(215 14% 70% / 0.35)",
        "label_bg": "hsl(220 18% 9%)"
      },
      "indicator_overlays": {
        "ema_fast": "#22C7D6",
        "ema_slow": "#AEB8C7",
        "bollinger": {
          "mid": "#22C7D6",
          "band": "hsl(190 85% 52% / 0.25)"
        }
      },
      "oscillator_panels": {
        "rsi": "#F6B73C",
        "macd": "#22C7D6",
        "stoch": "#AEB8C7",
        "adx": "#34C26A"
      },
      "rules": [
        "Non usare gradienti nel chart area",
        "Linee indicatori max 2px, preferire 1px",
        "Legende compatte in alto a destra con font-mono text-xs"
      ]
    },
    "recharts": {
      "equity_curve": {
        "line": "#22C7D6",
        "grid": "hsl(220 14% 18% / 0.7)",
        "tooltip": "bg-[hsl(var(--card))] border border-border rounded-lg shadow-[var(--shadow-elev-2)]"
      },
      "drawdown": {
        "area": "hsl(350 78% 52% / 0.35)",
        "stroke": "#E23B6B"
      }
    }
  },

  "states": {
    "loading": {
      "pattern": "Skeleton + shimmer leggero (solo opacity), evitare animazioni aggressive",
      "components": ["Skeleton", "Progress"],
      "copy_it": ["Caricamento dati…", "Calcolo segnali…", "Esecuzione backtest…"]
    },
    "empty": {
      "pattern": "Card con titolo + spiegazione + CTA",
      "examples_it": {
        "watchlist": "Nessun asset in watchlist. Aggiungi EURUSD, XAUUSD o NASDAQ per iniziare.",
        "strategies": "Nessuna strategia salvata. Crea una strategia nel Builder o genera con IA.",
        "alerts": "Nessun avviso attivo. Crea un avviso per ricevere notifiche sui segnali."
      }
    },
    "error": {
      "pattern": "Alert shadcn con azione 'Riprova' + dettagli espandibili",
      "copy_it": ["Errore nel recupero dati.", "Impossibile contattare il provider IA."]
    }
  },

  "motion": {
    "durations": {
      "fast": "120ms",
      "base": "160ms",
      "slow": "220ms"
    },
    "easing": {
      "standard": "cubic-bezier(0.2, 0.8, 0.2, 1)",
      "emphasis": "cubic-bezier(0.2, 1, 0.2, 1)"
    },
    "rules": [
      "Mai transition: all",
      "Animare solo opacity, color, shadow (non trasformare layout)",
      "Press feedback: scale 0.98 solo su bottoni",
      "Hover su righe tabella: cambio background + highlight bordo sinistro 2px"
    ],
    "optional_library": {
      "framer_motion": {
        "use_cases": ["entrance dei pannelli", "collasso sidebar", "toast/notification feed"],
        "install": "npm i framer-motion",
        "note": "Usare con parsimonia: 1–2 motion patterns per pagina"
      }
    }
  },

  "accessibility": {
    "contrast": "Target WCAG AA su dark bg; usare text-muted-foreground solo per label non critiche.",
    "focus": {
      "rule": "focus-visible ring sempre presente su controlli",
      "tailwind": "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[hsl(var(--ring))] focus-visible:ring-offset-2 focus-visible:ring-offset-[hsl(var(--background))]"
    },
    "keyboard": {
      "command_palette": "Command per ricerca simboli e azioni rapide",
      "tabs": "Tabs navigabili con frecce"
    },
    "reduced_motion": "Rispettare prefers-reduced-motion: ridurre shimmer e entrance"
  },

  "image_urls": {
    "policy": "App dashboard: evitare foto decorative. Usare solo piccole illustrazioni/texture per empty states (opzionale).",
    "recommended": [
      {
        "category": "empty-state",
        "description": "Pattern astratto scuro molto leggero (non gradiente saturo) per card vuote",
        "url": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5"
      }
    ]
  },

  "instructions_to_main_agent": {
    "theme_setup": [
      "Impostare .dark sul root (es. <html class=\"dark\"> o wrapper) come default.",
      "Sostituire i token .dark in index.css con quelli sopra (no trasparenze).",
      "Rimuovere/ignorare App.css centrato: non usare .App-header come layout dell'app."
    ],
    "provider_model_switcher": [
      "Creare un componente persistente in Header: DropdownMenu + Select per provider e modello.",
      "Mostrare anche in /strategies/ai come sezione dedicata.",
      "Aggiungere data-testid su entrambi (header e pagina)."
    ],
    "charts": [
      "lightweight-charts: applicare colori candela e griglia come specificato.",
      "recharts: usare tooltip scuro e linee sottili; evitare gradient fills estesi."
    ],
    "testing": [
      "Aggiungere data-testid a ogni elemento interattivo e a info critiche (badge segnale, confidenza, errori)."
    ]
  },

  "general_ui_ux_design_guidelines_appendix": "<General UI UX Design Guidelines>  \n    - You must **not** apply universal transition. Eg: `transition: all`. This results in breaking transforms. Always add transitions for specific interactive elements like button, input excluding transforms\n    - You must **not** center align the app container, ie do not add `.App { text-align: center; }` in the css file. This disrupts the human natural reading flow of text\n   - NEVER: use AI assistant Emoji characters like`🤖🧠💭💡🔮🎯📚🎭🎬🎪🎉🎊🎁🎀🎂🍰🎈🎨🎰💰💵💳🏦💎🪙💸🤑📊📈📉💹🔢🏆🥇 etc for icons. Always use **FontAwesome cdn** or **lucid-react** library already installed in the package.json\n\n **GRADIENT RESTRICTION RULE**\nNEVER use dark/saturated gradient combos (e.g., purple/pink) on any UI element.  Prohibited gradients: blue-500 to purple 600, purple 500 to pink-500, green-500 to blue-500, red to pink etc\nNEVER use dark gradients for logo, testimonial, footer etc\nNEVER let gradients cover more than 20% of the viewport.\nNEVER apply gradients to text-heavy content or reading areas.\nNEVER use gradients on small UI elements (<100px width).\nNEVER stack multiple gradient layers in the same viewport.\n\n**ENFORCEMENT RULE:**\n    • Id gradient area exceeds 20% of viewport OR affects readability, **THEN** use solid colors\n\n**How and where to use:**\n   • Section backgrounds (not content backgrounds)\n   • Hero section header content. Eg: dark to light to dark color\n   • Decorative overlays and accent elements only\n   • Hero section with 2-3 mild color\n   • Gradients creation can be done for any angle say horizontal, vertical or diagonal\n\n- For AI chat, voice application, **do not use purple color. Use color like light green, ocean blue, peach orange etc**\n\n</Font Guidelines>\n\n- Every interaction needs micro-animations - hover states, transitions, parallax effects, and entrance animations. Static = dead. \n   \n- Use 2-3x more spacing than feels comfortable. Cramped designs look cheap.\n\n- Subtle grain textures, noise overlays, custom cursors, selection states, and loading animations: separates good from extraordinary.\n   \n- Before generating UI, infer the visual style from the problem statement (palette, contrast, mood, motion) and immediately instantiate it by setting global design tokens (primary, secondary/accent, background, foreground, ring, state colors), rather than relying on any library defaults. Don't make the background dark as a default step, always understand problem first and define colors accordingly\n    Eg: - if it implies playful/energetic, choose a colorful scheme\n           - if it implies monochrome/minimal, choose a black–white/neutral scheme\n\n**Component Reuse:**\n\t- Prioritize using pre-existing components from src/components/ui when applicable\n\t- Create new components that match the style and conventions of existing components when needed\n\t- Examine existing components to understand the project's component patterns before creating new ones\n\n**IMPORTANT**: Do not use HTML based component like dropdown, calendar, toast etc. You **MUST** always use `/app/frontend/src/components/ui/ ` only as a primary components as these are modern and stylish component\n\n**Best Practices:**\n\t- Use Shadcn/UI as the primary component library for consistency and accessibility\n\t- Import path: ./components/[component-name]\n\n**Export Conventions:**\n\t- Components MUST use named exports (export const ComponentName = ...)\n\t- Pages MUST use default exports (export default function PageName() {...})\n\n**Toasts:**\n  - Use `sonner` for toasts\"\n  - Sonner component are located in `/app/src/components/ui/sonner.tsx`\n\nUse 2–4 color gradients, subtle textures/noise overlays, or CSS-based noise to avoid flat visuals.\n</General UI UX Design Guidelines>"
}
