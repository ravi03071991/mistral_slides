"use client";

import { useEffect, useRef } from "react";
import { Theme, Slide } from "@/lib/api";

interface ThemePreviewProps {
  theme: Theme | undefined;
  slides: Slide[];
  selectedIndex: number;
}

export default function ThemePreview({ theme, slides, selectedIndex }: ThemePreviewProps) {
  const slideRefs = useRef<(HTMLDivElement | null)[]>([]);
  const containerRef = useRef<HTMLDivElement>(null);

  // Scroll to selected slide when selectedIndex changes
  useEffect(() => {
    const slideElement = slideRefs.current[selectedIndex];
    if (slideElement && containerRef.current) {
      slideElement.scrollIntoView({ behavior: "smooth", block: "center" });
    }
  }, [selectedIndex]);

  if (!theme) {
    return (
      <div className="bg-gray-100 rounded-lg aspect-video flex items-center justify-center text-gray-400">
        Select a theme to preview
      </div>
    );
  }

  // Parse rgb string to get values
  const parseRgb = (rgbString: string) => {
    const match = rgbString.match(/rgb\((\d+),\s*(\d+),\s*(\d+)\)/);
    if (match) {
      return { r: parseInt(match[1]), g: parseInt(match[2]), b: parseInt(match[3]) };
    }
    return { r: 30, g: 41, b: 59 };
  };

  const bgColor = parseRgb(theme.bg_primary);
  const brightness = (bgColor.r * 299 + bgColor.g * 587 + bgColor.b * 114) / 1000;
  const textColor = brightness > 128 ? "text-gray-900" : "text-white";
  const textMuted = brightness > 128 ? "text-gray-600" : "text-gray-300";

  const renderSlide = (slide: Slide, index: number) => {
    const layout = slide.layout || "bullets";
    const isSelected = index === selectedIndex;

    return (
      <div
        key={index}
        ref={(el) => { slideRefs.current[index] = el; }}
        className={`flex-shrink-0 w-full transition-all duration-200 ${
          isSelected ? "ring-2 ring-blue-500 ring-offset-2 rounded-lg" : ""
        }`}
      >
        <div className={`text-xs mb-1 ${isSelected ? "text-blue-600 font-medium" : "text-gray-400"}`}>
          Slide {index + 1}
        </div>
        <div
          className="rounded-lg aspect-video overflow-hidden shadow-lg relative"
          style={{ backgroundColor: theme.bg_primary }}
        >
          {/* Left accent bar for most layouts */}
          {layout !== "title" && layout !== "big_number" && (
            <div
              className="absolute left-0 top-0 bottom-0 w-1.5"
              style={{ backgroundColor: theme.accent }}
            />
          )}

          {/* Top accent bar for title slide */}
          {layout === "title" && (
            <div
              className="absolute left-0 top-0 right-0 h-1.5"
              style={{ backgroundColor: theme.accent }}
            />
          )}

          {/* Content based on layout */}
          <div className={`p-4 ${layout === "title" || layout === "big_number" ? "" : "pl-5"} h-full flex flex-col`}>
            {layout === "title" && (
              <div className="flex-1 flex flex-col items-center justify-center text-center">
                <h2 className={`text-base font-bold mb-1 ${textColor}`}>
                  {slide.title}
                </h2>
                <div className="w-8 h-0.5 mb-2" style={{ backgroundColor: theme.accent }} />
                <p className={`text-xs ${textMuted}`}>{slide.subtitle}</p>
              </div>
            )}

            {layout === "section" && (
              <div className="flex-1 flex flex-col justify-center">
                <h2 className={`text-base font-bold ${textColor}`}>{slide.title}</h2>
                <div className="w-8 h-0.5 mt-1" style={{ backgroundColor: theme.accent }} />
              </div>
            )}

            {layout === "bullets" && (
              <>
                <h2 className={`text-sm font-bold mb-0.5 ${textColor}`}>{slide.title}</h2>
                <div className="w-6 h-0.5 mb-2" style={{ backgroundColor: theme.accent }} />
                <ul className={`space-y-1 text-xs ${textMuted}`}>
                  {slide.bullets?.slice(0, 4).map((bullet, i) => (
                    <li key={i} className="flex items-start gap-1">
                      <span style={{ color: theme.accent }}>●</span>
                      <span className="line-clamp-1">{bullet}</span>
                    </li>
                  ))}
                </ul>
              </>
            )}

            {layout === "two_column" && (
              <>
                <h2 className={`text-sm font-bold mb-0.5 ${textColor}`}>{slide.title}</h2>
                <div className="w-6 h-0.5 mb-2" style={{ backgroundColor: theme.accent }} />
                <div className="flex gap-2 flex-1">
                  <ul className={`flex-1 space-y-1 text-xs ${textMuted}`}>
                    {slide.left?.slice(0, 3).map((item, i) => (
                      <li key={i} className="flex items-start gap-1">
                        <span style={{ color: theme.accent }}>●</span>
                        <span className="line-clamp-1">{item}</span>
                      </li>
                    ))}
                  </ul>
                  <div className="w-px" style={{ backgroundColor: theme.accent }} />
                  <ul className={`flex-1 space-y-1 text-xs ${textMuted}`}>
                    {slide.right?.slice(0, 3).map((item, i) => (
                      <li key={i} className="flex items-start gap-1">
                        <span style={{ color: theme.accent }}>●</span>
                        <span className="line-clamp-1">{item}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              </>
            )}

            {layout === "big_number" && (
              <div
                className="flex-1 flex flex-col items-center justify-center text-center rounded-lg"
                style={{ backgroundColor: theme.accent }}
              >
                <span className="text-2xl font-bold text-white">{slide.number}</span>
                <span className="text-xs text-white/80 mt-1">{slide.description}</span>
              </div>
            )}

            {layout === "quote" && (
              <div className="flex-1 flex flex-col justify-center">
                <span className="text-2xl font-bold" style={{ color: theme.accent }}>"</span>
                <p className={`text-xs italic ${textColor} line-clamp-2`}>{slide.quote}</p>
                {slide.attribution && (
                  <p className="text-xs mt-1" style={{ color: theme.accent }}>— {slide.attribution}</p>
                )}
              </div>
            )}
          </div>
        </div>
      </div>
    );
  };

  return (
    <div className="space-y-3">
      <div className="flex items-center justify-between">
        <h3 className="font-medium text-gray-700">Preview: {theme.name}</h3>
        <span className="text-xs text-gray-400">{slides.length} slides</span>
      </div>

      {/* Scrollable slides container */}
      <div ref={containerRef} className="max-h-[500px] overflow-y-auto space-y-4 pr-2">
        {slides.map((slide, index) => renderSlide(slide, index))}
      </div>

      {/* Color swatches */}
      <div className="flex items-center gap-4 text-xs text-gray-500 pt-2 border-t">
        <div className="flex items-center gap-2">
          <div
            className="w-4 h-4 rounded border border-gray-200"
            style={{ backgroundColor: theme.bg_primary }}
          />
          <span>Background</span>
        </div>
        <div className="flex items-center gap-2">
          <div
            className="w-4 h-4 rounded border border-gray-200"
            style={{ backgroundColor: theme.accent }}
          />
          <span>Accent</span>
        </div>
        {theme.gradient && (
          <span className="text-blue-600">+ Gradient</span>
        )}
      </div>
    </div>
  );
}
