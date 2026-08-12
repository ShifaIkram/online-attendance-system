// 1. Countdown Timer
        var startTime = window.ATTENDANCE_CONFIG.startTime;
        var duration = window.ATTENDANCE_CONFIG.duration;

        setInterval(function() {
            var now = Math.floor(Date.now() / 1000);
            var endTime = startTime + duration;
            var remaining = endTime - now;
            var countdownEl = document.getElementById("countdown");

            if (remaining <= 0) {
                countdownEl.innerHTML = "EXPIRED (Auto-Locked)";
            } else {
                var m = Math.floor(remaining / 60);
                var s = remaining % 60;
                countdownEl.innerHTML = m + "m " + s + "s ";
            }
        }, 1000);

        // 2. Silent Background Data Updater (No page reload!)
        setInterval(function() {
            fetch('/api/teacher/data')
            .then(response => response.json())
            .then(data => {
                // Update PIN if it changed
                document.getElementById('live-pin').innerText = data.pin;

                // Update Table rows
                const presentStudents = data.present_students;
                const allStudentIds = Object.keys(data.all_students);

                allStudentIds.forEach(id => {
                    const row = document.getElementById('row-' + id);
                    if (!row) return;

                    const cells = row.getElementsByTagName('td');
                    if (presentStudents[id]) {
                        cells[2].innerHTML = '<span class="present">PRESENT</span>';
                        cells[3].innerText = presentStudents[id].time;
                        cells[4].innerText = presentStudents[id].receipt;
                    } else {
                        cells[2].innerHTML = '<span class="absent">ABSENT</span>';
                        cells[3].innerText = '-';
                        cells[4].innerText = '-';
                    }
                });
            });
        }, 3000); // Checks for updates every 3 seconds