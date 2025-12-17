def get_today_message(day):
    schedule = {
        "Monday": "ថ្ងៃនេះវេនសម្អាតរបស់ Mr. Mean",
        "Tuesday": "ថ្ងៃនេះវេនសម្អាតរបស់ Mr. Chythean",
        "Wednesday": "ថ្ងៃនេះវេនសម្អាតរបស់ Mr. Neath",
        "Thursday": "ថ្ងៃនេះវេនសម្អាតរបស់ Mr. Kineth",
        "Friday": "ថ្ងៃនេះវេនសម្អាតរបស់ Mr. Theang",
        "Saturday": "ថ្ងៃនេះវេនសម្អាតរបស់ Mr.Manith",
        "Sunday": "អត់ដឹងវេនណាគេទេ ណាទំនេរធ្វើទៅ!",
    }
    return schedule.get(day)
