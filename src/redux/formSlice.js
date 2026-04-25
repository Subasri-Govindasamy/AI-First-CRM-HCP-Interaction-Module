import { createSlice } from "@reduxjs/toolkit";

const initialState = {
  doctor_name: "",
  date: "",
  sentiment: "",
  summary: "",
  brochure_shared: "",
};

const formSlice = createSlice({
  name: "form",
  initialState,
  reducers: {
    updateForm: (state, action) => {
      return { ...state, ...action.payload };
    },
    resetForm: () => initialState,
  },
});

export const { updateForm, resetForm } = formSlice.actions;
export default formSlice.reducer;