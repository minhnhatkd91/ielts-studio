// Original teaching examples. No examiner band is assigned.
const writingExamples = {
  "Task 1 Academic — Map · Harbour Road, 2000 and 2025": {
    paragraphs: [
      "The two plans show how the area on either side of Harbour Road changed between 2000 and 2025. They cover the same stretch of road, from the wooded area in the west to the pier in the east.",
      "Overall, the area gained housing and new transport facilities. Although several sites changed considerably, the school and market remained in their original central locations.",
      "On the northern side of the road, the woods at the western end were converted into a park. The school immediately to the east of this site was still there in 2025. Beyond the school, however, the farmland shown on the earlier plan had been replaced by flats.",
      "South of the road, a bus station occupied the former car park by 2025. The market remained opposite the school, while the pier to the east was extended. A further change affected the entire length of Harbour Road, where a cycle lane was added alongside the existing road."
    ],
    notes: ["Overview nêu cả thay đổi và hai nơi giữ nguyên.","Hai đoạn thân bài đi từ tây sang đông ở từng phía của đường.","Were converted và was extended mô tả thay đổi khi đề không nêu người thực hiện."]
  },
  "Task 1 Academic — Process · Recycling office paper": {
    paragraphs: [
      "The diagram illustrates how used paper from offices is collected and processed so that it can be supplied to offices again as new sheets.",
      "Overall, the process starts with the collection and separation of waste paper. The material is then broken down and cleaned before it is formed into sheets, dried and prepared for delivery.",
      "First, used paper is placed in collection bins. Once the contents of the bins have been sorted by colour, the paper is shredded into small pieces. These pieces are mixed with warm water. The resulting mixture passes through a screen, which removes solid objects such as staples and pieces of plastic. Air bubbles are then used to remove ink from the mixture.",
      "In the next stage, the cleaned material is pressed into sheets. These are passed over heated rollers to dry them. Finally, the dry sheets are cut and packed. The finished paper is delivered to offices, where it is ready for use again."
    ],
    notes: ["Gom bước theo mục đích xử lý thay vì liệt kê rời rạc.","Which removes giải thích tác dụng của lưới lọc. These ở đoạn cuối thay cho sheets.","Chỉ mô tả nhiệt độ ở mức warm và heated vì đề không cho số cụ thể."]
  },
  "Task 1 Academic — Mixed charts · Commuting time and transport": {
    paragraphs: [
      "The figures show the average time people in one town spent travelling to work in 2010, 2015 and 2020. They also compare the proportions using four forms of transport at the beginning and end of this period.",
      "Overall, the average journey became shorter. Cars remained the most common means of transport, although their share fell as all three alternatives gained ground.",
      "In 2010, a one-way journey to work took an average of 36 minutes. This figure fell slightly to 34 minutes in 2015. The decline was greater over the next five years, bringing the average down to 29 minutes in 2020.",
      "The proportion travelling by car dropped from 60% to 42%, a fall of 18 percentage points. Bus use increased from 25% to 30%, so the gap between cars and buses narrowed considerably. Cycling recorded the largest gain, more than doubling from 10% to 21%. Walking remained the least popular option, rising from 5% to 7%."
    ],
    notes: ["Overview bao quát cả thời gian và phương tiện.","60% xuống 42% là giảm 18 điểm phần trăm. More than doubling mô tả 10% lên 21%.","Dữ liệu chỉ cho biết hai xu hướng diễn ra cùng thời kỳ."]
  },
  "Task 2 — Free university education": {
    paragraphs: [
      "Some people argue that students should be able to attend university without paying tuition fees, whatever their family income. I agree that nobody should lose a place because they cannot afford it. However, I would give priority to students who need financial support and ask wealthier families to contribute.",
      "The strongest argument for free tuition is that it gives capable students a wider choice. A young person from a low-income household may decide against studying engineering, for example, because the family needs money immediately. Removing fees would make university a more realistic option. In the longer term, the community could also benefit from the skills that this student develops.",
      "However, paying the fees of every student would leave less public money for other forms of support. Tuition is only one part of the cost of a degree. A student who lives far from campus may struggle to pay rent and travel expenses even when classes are free. If the government paid the full fees of a student whose parents could comfortably afford them, it might have to turn down another student's application for help with accommodation.",
      "A practical solution would be to link support to household income. Students from the poorest families could receive both free tuition and a living allowance. Those in the middle could pay a smaller fee, with contributions increasing gradually as income rises. This would also avoid a sudden jump in costs for families just above a fixed income limit.",
      "In conclusion, I support free university education for students who would otherwise be unable to attend. Asking those with greater resources to contribute would allow public funding to cover a wider range of barriers to study."
    ],
    notes: ["Mở bài nêu mức độ đồng ý và điều kiện. Kết luận giữ đúng lập trường.","Ví dụ tiền thuê nhà giải thích vì sao miễn học phí chưa giải quyết mọi rào cản.","Thử sửa câu chung chung Education is good thành một câu nêu người hưởng lợi, chi phí cụ thể và hệ quả."]
  }
};

function writingExample(title) {
  const example = writingExamples[title];
  if (!example) return "";
  return `<details class="question-card"><summary>Bài mẫu tham khảo và phân tích · ${wordCount(example.paragraphs.join(" "))} từ</summary>
    ${example.paragraphs.map(line=>`<p>${esc(line)}</p>`).join("")}
    <h4>Điểm cần học</h4><ul>${example.notes.map(note=>`<li>${esc(note)}</li>`).join("")}</ul></details>`;
}
