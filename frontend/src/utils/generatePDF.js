import { jsPDF } from 'jspdf';
import { FIELDS, DISCLAIMER, LIMITATION, verdict, percent, when } from './fields';

export default function generatePDF(r) {
  const doc = new jsPDF();
  let y = 50;
  const line = (label, value) => {
    doc.setFont('helvetica', 'normal').text(label, 20, y);
    // The built-in PDF font lacks some symbols
    doc.setFont('helvetica', 'bold').text(String(value), 120, y);
    y += 10;
  };
  doc.setFillColor(14, 116, 144).rect(0, 0, 210, 32, 'F');
  doc.setTextColor(255).setFontSize(20).text('DiabCare AI', 20, 15);
  doc.setFontSize(12).text('Diabetes Prediction Report', 20, 25);
  doc.setTextColor(20).setFontSize(11);
  line('Date and time', when(r.created_at));
  line('Prediction result', verdict(r.prediction));
  line('Model-predicted probability', percent(r.probability));
  y += 6;
  FIELDS.forEach((f) => line(f.label.replace('µ', 'u').replace('²', '2'), r.inputs[f.key]));
  doc.setFont('helvetica', 'normal').setFontSize(9);
  doc.text(doc.splitTextToSize(`${DISCLAIMER} ${LIMITATION}`, 170), 20, y + 12);
  doc.save('DiabCare-Prediction-Report.pdf');
}
