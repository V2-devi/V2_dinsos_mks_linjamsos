import { useId, useState } from "react";

export default function ResponsiveSidebar({ children }) {
  const [isOpen, setIsOpen] = useState(false);
  const menuId = useId();

  return (
    <aside className="sidebar">
      <button
        type="button"
        className="sidebar-toggle"
        aria-expanded={isOpen}
        aria-controls={menuId}
        onClick={() => setIsOpen((open) => !open)}
      >
        <span>Menu navigasi SICADAS</span>
        <span aria-hidden="true">{isOpen ? "\u2212" : "+"}</span>
      </button>
      <div id={menuId} className={`sidebar-content${isOpen ? " is-open" : ""}`}>
        {children}
      </div>
    </aside>
  );
}
