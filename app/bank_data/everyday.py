"""Original introductory vocabulary. Each line pairs two bilingual examples."""
from .vocab_topics_part1 import make_card

UNITS = [
    ("Sinh hoạt hằng ngày", "Daily routines", """
wake up|weɪk ʌp|v|thức giấc|stop sleeping|wake (v), awake (adj)|I wake up at six.|Tôi thức giấc lúc sáu giờ.|When do you wake up?|Bạn thức giấc lúc nào?
get dressed|ɡet drest|v|mặc quần áo|put on clothes|dress (v/n)|I get dressed after breakfast.|Tôi mặc quần áo sau bữa sáng.|The children get dressed quickly.|Bọn trẻ mặc đồ rất nhanh.
have breakfast|hæv ˈbrekfəst|v|ăn sáng|eat breakfast|breakfast (n)|We have breakfast together.|Chúng tôi ăn sáng cùng nhau.|Do you have breakfast at home?|Bạn ăn sáng ở nhà à?
leave home|liːv həʊm|v|rời nhà|go out of the house|leave (v), left (past)|I leave home before seven.|Tôi rời nhà trước bảy giờ.|We leave home early on Mondays.|Thứ Hai chúng tôi rời nhà sớm.
on time|ɒn taɪm|adv|đúng giờ|as scheduled|time (n)|I arrived on time.|Tôi đến đúng giờ.|The train rarely runs on time.|Tàu hiếm khi chạy đúng giờ.
usually|ˈjuːʒuəli|adv|thường|normally|usual (adj)|I usually walk.|Tôi thường đi bộ.|She is usually busy.|Cô ấy thường bận.
sometimes|ˈsʌmtaɪmz|adv|đôi khi|occasionally|time (n)|I sometimes cook.|Đôi khi tôi nấu ăn.|Sometimes we eat out.|Đôi khi chúng tôi ăn ngoài.
take a break|teɪk ə breɪk|v|nghỉ một lát|have a rest|break (n/v)|Let's take a break.|Mình nghỉ một lát nhé.|I take a break every hour.|Mỗi giờ tôi nghỉ một lát.
do the dishes|duː ðə ˈdɪʃɪz|v|rửa bát|wash up|dish (n)|I do the dishes at night.|Tôi rửa bát vào buổi tối.|We take turns to do the dishes.|Chúng tôi thay nhau rửa bát.
go to bed|ɡəʊ tə bed|v|đi ngủ|turn in|bedtime (n)|I go to bed early.|Tôi đi ngủ sớm.|What time do you go to bed?|Bạn đi ngủ lúc mấy giờ?
"""),
    ("Nhà ở và khu phố","Home and neighbourhood","""
rent|rent|n|tiền thuê nhà|rental payment|rent (v), rental (n)|My rent is low.|Tiền thuê nhà của tôi thấp.|Does the rent include water?|Tiền thuê có bao gồm tiền nước không?
flat|flæt|n|căn hộ|apartment|flatmate (n)|I share a flat.|Tôi ở chung một căn hộ.|Our flat has two rooms.|Căn hộ có hai phòng.
landlord|ˈlændlɔːd|n|chủ nhà cho thuê|property owner renting out a home|landlady (n)|I called the landlord.|Tôi đã gọi chủ nhà.|Our landlord fixed the door.|Chủ nhà sửa cửa.
deposit|dɪˈpɒzɪt|n|tiền đặt cọc|security payment|deposit (v)|I paid a deposit.|Tôi đã đặt cọc.|Can I get my deposit back?|Tôi lấy lại tiền cọc được không?
upstairs|ˌʌpˈsteəz|adv|ở tầng trên|on a higher floor|stairs (n)|My room is upstairs.|Phòng tôi ở trên gác.|Please go upstairs.|Mời bạn lên tầng.
opposite|ˈɒpəzɪt|prep|đối diện|across from|opposition (n)|We live opposite a park.|Chúng tôi sống đối diện công viên.|The shop is opposite the bank.|Cửa hàng đối diện ngân hàng.
nearby|ˌnɪəˈbaɪ|adv|gần đây về vị trí|close by|near (prep)|My parents live nearby.|Bố mẹ tôi sống gần đây.|Is there a shop nearby?|Gần đây có cửa hàng nào không?
quiet|ˈkwaɪət|adj|yên tĩnh|peaceful|quietly (adv)|Our street is quiet.|Phố chúng tôi yên tĩnh.|I need a quiet room.|Tôi cần phòng yên tĩnh.
crowded|ˈkraʊdɪd|adj|đông đúc|full of people|crowd (n)|The market is crowded.|Chợ rất đông.|It gets crowded at noon.|Buổi trưa nơi này đông đúc.
move in|muːv ɪn|v|dọn đến ở|start living there|move (n/v)|We move in tomorrow.|Ngày mai chúng tôi dọn đến.|When can I move in?|Khi nào tôi có thể dọn đến?
"""),
    ("Mua sắm và ăn uống","Shopping and food","""
receipt|rɪˈsiːt|n|biên lai|proof of purchase|receive (v)|Keep the receipt.|Hãy giữ biên lai.|Can I have a receipt?|Cho tôi xin biên lai nhé?
refund|ˈriːfʌnd|n|khoản hoàn tiền|money back|refundable (adj)|I asked for a refund.|Tôi yêu cầu hoàn tiền.|The shop offered a full refund.|Cửa hàng đề nghị hoàn toàn bộ tiền.
discount|ˈdɪskaʊnt|n|giảm giá|price reduction|discounted (adj)|Students get a discount.|Sinh viên được giảm giá.|Is there a group discount?|Có giảm giá cho nhóm không?
afford|əˈfɔːd|v|có đủ tiền|have enough money for|affordable (adj)|I cannot afford a car.|Tôi không đủ tiền mua ô tô.|Can we afford to eat out?|Ta có đủ tiền ăn ngoài không?
cash|kæʃ|n|tiền mặt|notes and coins|cashless (adj)|I paid in cash.|Tôi trả tiền mặt.|Do you accept cash?|Bạn nhận tiền mặt chứ?
order|ˈɔːdə|v|gọi món|ask for food|order (n)|Can we order now?|Chúng tôi gọi món được chưa?|I often order soup.|Tôi thường gọi súp.
portion|ˈpɔːʃən|n|khẩu phần|serving|portion (v)|One portion is enough.|Một phần là đủ.|We shared a large portion.|Chúng tôi chia nhau một phần lớn.
fresh|freʃ|adj|tươi|recently picked or made|freshness (n)|I buy fresh fruit.|Tôi mua trái cây tươi.|The bread smells fresh.|Bánh mì có mùi thơm mới nướng.
ingredient|ɪnˈɡriːdiənt|n|nguyên liệu|component of a dish|ingredients (plural)|Rice is the main ingredient.|Gạo là nguyên liệu chính.|One ingredient is missing.|Còn thiếu một nguyên liệu.
book a table|bʊk ə ˈteɪbəl|v|đặt bàn|reserve a table|booking (n)|I'd like to book a table.|Tôi muốn đặt bàn.|Should we book a table for four?|Ta đặt bàn cho bốn người nhé?
"""),
    ("Đi lại và đặt lịch","Travel and appointments","""
single ticket|ˈsɪŋɡəl ˈtɪkɪt|n|vé một chiều|one-way ticket|ticket (n)|A single ticket costs five pounds.|Vé một chiều giá năm bảng.|I need a single ticket to York.|Tôi cần vé một chiều tới York.
return ticket|rɪˈtɜːn ˈtɪkɪt|n|vé khứ hồi|round-trip ticket|return (v)|I bought a return ticket.|Tôi mua vé khứ hồi.|How much is a return ticket?|Vé khứ hồi bao nhiêu?
platform|ˈplætfɔːm|n|sân ga|train boarding area|platforms (plural)|Wait on platform two.|Đợi ở sân ga số hai.|Which platform do we need?|Chúng ta cần đến sân ga nào?
delay|dɪˈleɪ|n|sự chậm trễ|hold-up|delayed (adj)|There was a short delay.|Có một chút chậm trễ.|Fog caused the delay.|Sương mù gây chậm trễ.
change trains|tʃeɪndʒ treɪnz|v|đổi tàu|transfer to another train|change (v/n)|We change trains in Leeds.|Chúng tôi đổi tàu ở Leeds.|Do I need to change trains?|Tôi cần đổi tàu không?
appointment|əˈpɔɪntmənt|n|cuộc hẹn|arranged meeting|appoint (v)|I have a dental appointment.|Tôi có hẹn khám răng.|Can I move my appointment?|Tôi đổi lịch hẹn được không?
available|əˈveɪləbəl|adj|còn trống, có thể dùng|free to use|availability (n)|Is a seat available?|Còn chỗ trống không?|I am available on Friday.|Thứ Sáu tôi rảnh.
cancel|ˈkænsəl|v|hủy|call off|cancellation (n)|Please cancel my booking.|Hãy hủy đặt chỗ của tôi.|They may cancel the trip.|Họ có thể hủy chuyến đi.
confirm|kənˈfɜːm|v|xác nhận|verify|confirmation (n)|Please confirm the date.|Vui lòng xác nhận ngày.|Can you confirm your address?|Bạn xác nhận địa chỉ được không?
postcode|ˈpəʊstkəʊd|n|mã bưu chính|postal code|post (n)|What is your postcode?|Mã bưu chính của bạn là gì?|I wrote the wrong postcode.|Tôi viết sai mã bưu chính.
""")]


def everyday_topics():
    topics = []
    labels = dict(n="Danh từ", v="Động từ hoặc cụm động từ", adj="Tính từ",
                  adv="Trạng từ hoặc cụm trạng từ", prep="Giới từ")
    for number, (title, subtitle, lines) in enumerate(UNITS, 16):
        cards = []
        for index, line in enumerate(lines.strip().splitlines(), 1):
            term, ipa, pos, meaning, alternative, family, *examples = line.split("|")
            cards.append(make_card(f"daily-{number}-{index}", term, f"/{ipa}/", labels[pos],
                                   meaning, examples[1], [alternative], family, *examples, band="Nền tảng"))
        topics.append(dict(id=f"vt-daily-{number}", code=str(number), title=title, subtitle=subtitle,
                           accent="mint", desc_vi="Từ nền tảng cho hội thoại và Listening Part 1.", cards=cards))
    return topics
