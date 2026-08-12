function submitAttendance() {
            const studentId = document.getElementById('studentId').value;
            const pin = document.getElementById('pin').value;
            const msgDiv = document.getElementById('message');
            const receiptDiv = document.getElementById('receipt');

            if(!studentId || !pin) {
                msgDiv.style.color = '#cf6679';
                msgDiv.innerText = 'Please fill all fields!';
                return;
            }

            fetch('/api/mark', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ student_id: studentId, pin: pin })
            })
            .then(response => response.json())
            .then(data => {
                msgDiv.innerText = '';
                if(data.success) {
                    msgDiv.style.color = '#03dac6';
                    msgDiv.innerText = data.message;
                    document.getElementById('recName').innerText = "Name: " + data.name;
                    document.getElementById('recSubject').innerText = "Subject: " + data.subject;
                    document.getElementById('recTime').innerText = "Time: " + data.time;
                    document.getElementById('recId').innerText = data.receipt;
                    receiptDiv.style.display = 'block';
                } else {
                    msgDiv.style.color = '#cf6679';
                    msgDiv.innerText = 'X ' + data.message;
                    receiptDiv.style.display = 'none';
                }
            });
        }