from .anti_cheat import get_exam_features


def evaluate(session_state, questions, answers):
    benar = 0
    salah = 0

    for q in questions:
        qid = q["id"]
        kunci = q["kunci"]
        jawaban = answers.get(qid)
        if jawaban is None:
            continue
        if jawaban == kunci:
            benar += 1
        else:
            salah += 1

    total = benar + salah
    skor = 0
    if total > 0:
        skor = round(100 * benar / float(total), 2)

    fitur = get_exam_features(session_state)

    # Deteksi sederhana: suspicious jika durasi terlalu pendek atau terlalu banyak tab switch / paste
    suspicious = (
        fitur["durasi_detik"] < 0.3 * session_state.get("max_duration", 1)
        or fitur["tab_switch_count"] > 10
        or fitur["paste_attempt_count"] > 5
    )

    status_ai = "Suspicious" if suspicious else "Normal"

    # Skor anomali sederhana
    anomaly_score = 0
    if suspicious:
        anomaly_score = 1.0
    else:
        anomaly_score = 0.0

    return skor, benar, salah, fitur, status_ai, anomaly_score
