export default function FormPanel({ formData }) {

  return (
    <div>
      <h2 style={{ marginBottom: "20px" }}>Log Interaction</h2>

      <Field label="HCP Name" value={formData.doctor_name} />
      <Field label="Date" value={formData.date} />
      <Field label="Sentiment" value={formData.sentiment} />
      
      <label>Summary</label>
      <textarea value={formData.summary || ""} readOnly style={textareaStyle} />

      <Field label="Brochure Shared" value={formData.brochure_shared} />
    </div>
  );
}

function Field({ label, value }) {
  return (
    <>
      <label style={{ fontWeight: "500" }}>{label}</label>
      <input value={value || ""} readOnly style={inputStyle} />
    </>
  );
}

const inputStyle = {
  width: "100%",
  padding: "10px",
  marginBottom: "15px",
  borderRadius: "8px",
  border: "1px solid #ddd",
  backgroundColor: "#f9fafb"
};

const textareaStyle = {
  width: "100%",
  height: "100px",
  padding: "10px",
  borderRadius: "8px",
  border: "1px solid #ddd",
  marginBottom: "15px",
  backgroundColor: "#f9fafb"
};