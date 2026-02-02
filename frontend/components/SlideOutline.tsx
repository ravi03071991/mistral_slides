"use client";

import { useState } from "react";
import { Slide } from "@/lib/api";

interface SlideOutlineProps {
  slides: Slide[];
  selectedIndex: number;
  onSelectSlide: (index: number) => void;
  onUpdateSlide: (index: number, slide: Slide) => void;
}

interface EditingState {
  index: number;
  slide: Slide;
}

const layoutLabels: Record<string, string> = {
  title: "Cover",
  section: "Section",
  bullets: "Bullets",
  two_column: "Two Column",
  big_number: "Stats",
  quote: "Quote",
};

function getSlideDescription(slide: Slide): string {
  if (slide.layout === "title") {
    return slide.subtitle || "";
  }
  if (slide.layout === "bullets" && slide.bullets) {
    return slide.bullets.join(" | ");
  }
  if (slide.layout === "two_column") {
    const left = slide.left?.join(", ") || "";
    const right = slide.right?.join(", ") || "";
    return `Left: ${left} | Right: ${right}`;
  }
  if (slide.layout === "big_number") {
    return `${slide.number} - ${slide.description || ""}`;
  }
  if (slide.layout === "quote") {
    return `"${slide.quote}" ${slide.attribution ? `- ${slide.attribution}` : ""}`;
  }
  if (slide.layout === "section") {
    return "";
  }
  return "";
}

function getSlideTitle(slide: Slide): string {
  if (slide.layout === "big_number") {
    return slide.description || slide.number || "Stats";
  }
  if (slide.layout === "quote") {
    return slide.quote?.slice(0, 50) + "..." || "Quote";
  }
  return slide.title || "Untitled";
}

export default function SlideOutline({ slides, selectedIndex, onSelectSlide, onUpdateSlide }: SlideOutlineProps) {
  const [editing, setEditing] = useState<EditingState | null>(null);

  const startEditing = (index: number, slide: Slide, e: React.MouseEvent) => {
    e.stopPropagation();
    setEditing({ index, slide: { ...slide } });
  };

  const cancelEditing = () => {
    setEditing(null);
  };

  const saveEditing = () => {
    if (editing) {
      onUpdateSlide(editing.index, editing.slide);
      setEditing(null);
    }
  };

  const updateEditingField = (field: keyof Slide, value: string | string[]) => {
    if (editing) {
      setEditing({
        ...editing,
        slide: { ...editing.slide, [field]: value },
      });
    }
  };

  const updateBullet = (bulletIndex: number, value: string) => {
    if (editing && editing.slide.bullets) {
      const newBullets = [...editing.slide.bullets];
      newBullets[bulletIndex] = value;
      updateEditingField("bullets", newBullets);
    }
  };

  const updateColumnItem = (column: "left" | "right", itemIndex: number, value: string) => {
    if (editing) {
      const items = editing.slide[column] || [];
      const newItems = [...items];
      newItems[itemIndex] = value;
      updateEditingField(column, newItems);
    }
  };

  const renderEditForm = (slide: Slide) => {
    const layout = slide.layout;

    return (
      <div className="space-y-3" onClick={(e) => e.stopPropagation()}>
        {(layout === "title" || layout === "section" || layout === "bullets" || layout === "two_column") && (
          <div>
            <label className="block text-xs font-medium text-gray-500 mb-1">Title</label>
            <input
              type="text"
              value={slide.title || ""}
              onChange={(e) => updateEditingField("title", e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
        )}

        {layout === "title" && (
          <div>
            <label className="block text-xs font-medium text-gray-500 mb-1">Subtitle</label>
            <input
              type="text"
              value={slide.subtitle || ""}
              onChange={(e) => updateEditingField("subtitle", e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
        )}

        {layout === "bullets" && slide.bullets && (
          <div>
            <label className="block text-xs font-medium text-gray-500 mb-1">Bullet Points</label>
            <div className="space-y-2">
              {slide.bullets.map((bullet, i) => (
                <input
                  key={i}
                  type="text"
                  value={bullet}
                  onChange={(e) => updateBullet(i, e.target.value)}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                  placeholder={`Bullet ${i + 1}`}
                />
              ))}
            </div>
          </div>
        )}

        {layout === "two_column" && (
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-xs font-medium text-gray-500 mb-1">Left Column</label>
              <div className="space-y-2">
                {(slide.left || []).map((item, i) => (
                  <input
                    key={i}
                    type="text"
                    value={item}
                    onChange={(e) => updateColumnItem("left", i, e.target.value)}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                  />
                ))}
              </div>
            </div>
            <div>
              <label className="block text-xs font-medium text-gray-500 mb-1">Right Column</label>
              <div className="space-y-2">
                {(slide.right || []).map((item, i) => (
                  <input
                    key={i}
                    type="text"
                    value={item}
                    onChange={(e) => updateColumnItem("right", i, e.target.value)}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                  />
                ))}
              </div>
            </div>
          </div>
        )}

        {layout === "big_number" && (
          <>
            <div>
              <label className="block text-xs font-medium text-gray-500 mb-1">Number/Stat</label>
              <input
                type="text"
                value={slide.number || ""}
                onChange={(e) => updateEditingField("number", e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div>
              <label className="block text-xs font-medium text-gray-500 mb-1">Description</label>
              <input
                type="text"
                value={slide.description || ""}
                onChange={(e) => updateEditingField("description", e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
          </>
        )}

        {layout === "quote" && (
          <>
            <div>
              <label className="block text-xs font-medium text-gray-500 mb-1">Quote</label>
              <textarea
                value={slide.quote || ""}
                onChange={(e) => updateEditingField("quote", e.target.value)}
                rows={2}
                className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div>
              <label className="block text-xs font-medium text-gray-500 mb-1">Attribution</label>
              <input
                type="text"
                value={slide.attribution || ""}
                onChange={(e) => updateEditingField("attribution", e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
          </>
        )}

        <div className="flex gap-2 pt-2">
          <button
            onClick={saveEditing}
            className="px-3 py-1.5 bg-blue-600 text-white text-sm rounded-md hover:bg-blue-700"
          >
            Save
          </button>
          <button
            onClick={cancelEditing}
            className="px-3 py-1.5 bg-gray-100 text-gray-700 text-sm rounded-md hover:bg-gray-200"
          >
            Cancel
          </button>
        </div>
      </div>
    );
  };

  return (
    <div className="bg-white rounded-lg shadow-sm border border-gray-200">
      <div className="flex items-center gap-2 px-4 py-3 border-b border-gray-200">
        <svg className="w-5 h-5 text-gray-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
        </svg>
        <span className="font-medium text-gray-700">Slide Outline</span>
        <span className="text-gray-400">|</span>
        <span className="text-gray-500 text-sm">Click edit to modify content</span>
      </div>

      <div className="divide-y divide-gray-100 max-h-[400px] overflow-y-auto">
        {slides.map((slide, index) => {
          const isEditing = editing?.index === index;

          return (
            <div
              key={index}
              onClick={() => !isEditing && onSelectSlide(index)}
              className={`px-4 py-4 transition-colors ${
                isEditing
                  ? "bg-yellow-50 border-l-2 border-l-yellow-500"
                  : selectedIndex === index
                  ? "bg-blue-50 border-l-2 border-l-blue-500 cursor-pointer"
                  : "hover:bg-gray-50 border-l-2 border-l-transparent cursor-pointer"
              }`}
            >
              <div className="flex items-start gap-4">
                <span className={`text-sm font-medium w-6 pt-0.5 ${
                  isEditing ? "text-yellow-600" : selectedIndex === index ? "text-blue-600" : "text-gray-400"
                }`}>
                  {String(index + 1).padStart(2, "0")}
                </span>
                <div className="flex-1 min-w-0">
                  {isEditing ? (
                    renderEditForm(editing.slide)
                  ) : (
                    <>
                      <div className="flex items-center gap-2 mb-1">
                        <h3 className={`font-semibold truncate ${
                          selectedIndex === index ? "text-blue-900" : "text-gray-900"
                        }`}>
                          {getSlideTitle(slide)}
                        </h3>
                        <span className={`inline-flex items-center px-2 py-0.5 rounded text-xs font-medium border ${
                          selectedIndex === index
                            ? "bg-blue-100 text-blue-700 border-blue-200"
                            : "bg-blue-50 text-blue-700 border-blue-100"
                        }`}>
                          {layoutLabels[slide.layout] || slide.layout}
                        </span>
                        <button
                          onClick={(e) => startEditing(index, slide, e)}
                          className="ml-auto p-1 text-gray-400 hover:text-blue-600 hover:bg-blue-50 rounded"
                          title="Edit slide"
                        >
                          <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15.232 5.232l3.536 3.536m-2.036-5.036a2.5 2.5 0 113.536 3.536L6.5 21.036H3v-3.572L16.732 3.732z" />
                          </svg>
                        </button>
                      </div>
                      <p className={`text-sm line-clamp-2 ${
                        selectedIndex === index ? "text-blue-700" : "text-gray-600"
                      }`}>
                        {getSlideDescription(slide)}
                      </p>
                    </>
                  )}
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
