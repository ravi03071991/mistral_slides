"use client";

import { Theme } from "@/lib/api";

interface ThemeSelectorProps {
  themes: Theme[];
  selectedTheme: string;
  onSelectTheme: (themeId: string) => void;
}

export default function ThemeSelector({ themes, selectedTheme, onSelectTheme }: ThemeSelectorProps) {
  return (
    <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-4">
      <h3 className="font-medium text-gray-700 mb-4">Select Theme</h3>
      <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
        {themes.map((theme) => (
          <button
            key={theme.id}
            onClick={() => onSelectTheme(theme.id)}
            className={`relative p-3 rounded-lg border-2 transition-all ${
              selectedTheme === theme.id
                ? "border-blue-500 ring-2 ring-blue-200"
                : "border-gray-200 hover:border-gray-300"
            }`}
          >
            <div className="flex flex-col items-center gap-2">
              <div
                className="w-full h-12 rounded-md flex items-end overflow-hidden"
                style={{ backgroundColor: theme.bg_primary }}
              >
                <div
                  className="w-1 h-full"
                  style={{ backgroundColor: theme.accent }}
                />
                <div
                  className="flex-1 h-1"
                  style={{ backgroundColor: theme.accent }}
                />
              </div>
              <span className="text-sm font-medium text-gray-700">{theme.name}</span>
            </div>
            {selectedTheme === theme.id && (
              <div className="absolute top-1 right-1 w-5 h-5 bg-blue-500 rounded-full flex items-center justify-center">
                <svg className="w-3 h-3 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={3} d="M5 13l4 4L19 7" />
                </svg>
              </div>
            )}
          </button>
        ))}
      </div>
    </div>
  );
}
