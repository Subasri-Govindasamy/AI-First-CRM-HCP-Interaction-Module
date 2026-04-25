import { useState } from "react";
import FormPanel from "./FormPanel";
import ChatPanel from "./ChatPanel";

export default function Layout() {
  const [formData, setFormData] = useState({
    doctor_name: "",
    date: "",
    sentiment: "",
    summary: "",
    brochure_shared: ""
  });

  return (
    <div style={{
      display: "flex",
      height: "100vh",
      fontFamily: "Inter, sans-serif",
      backgroundColor: "#f5f7fb"
    }}>
      
      {/* LEFT PANEL */}
      <div style={{
        flex: 2,
        padding: "40px",
        background: "#ffffff",
        borderRight: "1px solid #e5e7eb"
      }}>
        <FormPanel formData={formData} />
      </div>

      {/* RIGHT PANEL */}
      <div style={{
        flex: 1,
        padding: "30px",
        background: "#fafafa"
      }}>
        <ChatPanel formData={formData} setFormData={setFormData} />
      </div>

    </div>
  );
}