                make_my_stats(
                    group_id,
                    user_id,
                    user_name
                )
            )

            continue

        # =================================================
        # 일반 메시지
        # =================================================

        if is_laughter_only(text):
            # 웃음만 있는 메시지는 기존처럼 소통량 저장에서는 제외하지만,
            # AI는 해당 메시지에도 반응하도록 한다.
            maybe_start_random_ai(group_id)
            continue

        saved = save_chat_message(
            group_id,
            user_id,
            user_name,
            text,
            event_time
        )

        if saved:
            maybe_start_random_ai(group_id)

    return "OK", 200


# =========================================================
# 실행
# =========================================================

if __name__ == "__main__":

    port = int(
        os.environ.get(
            "PORT",
            "10000"
        )
    )

    app.run(
        host="0.0.0.0",
        port=port
    )
