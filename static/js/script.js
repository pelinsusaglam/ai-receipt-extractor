const navDashboard = document.getElementById('nav-dashboard');
const navGecmis = document.getElementById('nav-gecmis');

const dashboardPage = document.getElementById('dashboard-page');
const gecmisPage = document.getElementById('gecmis-page');

const confirmBtn = document.querySelector('.confirm-button');
const uploadBtn = document.querySelector('.upload-button');
const fileInput = document.getElementById('file-input');

let currentExtractData = null;
let allReceipts = [];
let currentPage = 1;
const itemsPerPage = 6;

navDashboard.addEventListener('click', function () {
    dashboardPage.classList.remove('hidden');
    gecmisPage.classList.add('hidden');
});

navGecmis.addEventListener('click', function () {
    gecmisPage.classList.remove('hidden');
    dashboardPage.classList.add('hidden');
});

uploadBtn.addEventListener('click', function () {
    fileInput.click();
});


fileInput.addEventListener('change', function (event) {
    const file = event.target.files[0];
    if (file && file.type.startsWith('image/')) {

        const reader = new FileReader();
        reader.onload = function (e) {
            const imageSection = document.querySelector('.image-section');
            imageSection.innerHTML = `<img src="${e.target.result}" alt="Yüklenen Fiş">`;
        };
        reader.readAsDataURL(file);

        const textSection = document.querySelector('.text-section');
        textSection.innerHTML = `
            <div class="placeholder-box">
                <i class="fa-solid fa-spinner fa-spin placeholder-icon"></i>
                <p>Yapay zeka fiş verilerini analiz ediyor, lütfen bekleyin...</p>
            </div>
        `;

        const formData = new FormData();
        formData.append('file', file);

        fetch('/api/analyze', {
            method: 'POST',
            body: formData
        })
            .then(response => response.json())
            .then(result => {
                console.log("Analiz Sonucu:", result);
                if (result.status === 'success' && result.data) {
                    currentExtractData = result.data;
                    const d = result.data;
                    const currency = d.currency_unit || '₺';

                    textSection.innerHTML = `
                    <div style="width: 100%; text-align: left; padding: 10px;">
                        <h3 style="margin-top:0; color: #1e293b;">${d.company_name || 'Mağaza Adı Okunamadı'}</h3>
                        <p style="font-size: 13px;"><strong>Tarih:</strong> ${d.receipt_date || '-'} | <strong>Fiş No:</strong> ${d.receipt_no || '-'}</p>
                        <hr style="border: 0; border-top: 1px solid #e2e8f0; margin: 10px 0;">
                        
                        <table style="width:100%; border-collapse: collapse; font-size: 13px;">
                            <thead>
                                <tr style="background: #f8fafc; text-align: left;">
                                    <th style="padding: 6px;">Ürün</th>
                                    <th style="padding: 6px;">KDV</th>
                                    <th style="padding: 6px; text-align: right;">Fiyat</th>
                                </tr>
                            </thead>
                            <tbody>
                                ${(d.items || []).map(item => `
                                    <tr style="border-bottom: 1px solid #f1f5f9;">
                                        <td style="padding: 6px;">${item.product_name}</td>
                                        <td style="padding: 6px;">%${item.unit_vat}</td>
                                        <td style="padding: 6px; text-align: right;">${item.unit_price} ${currency}</td>
                                    </tr>
                                `).join('')}
                            </tbody>
                        </table>
                        
                        <div style="margin-top: 15px; text-align: right; font-size: 14px;">
                            <p style="margin:2px 0;"><strong>Toplam KDV:</strong> ${d.total_tax || 0} ${currency}</p>
                            <h4 style="margin:5px 0; color: #2563eb;">Toplam Tutar: ${d.total_amount || 0} ${currency}</h4>
                        </div>
                    </div>
                `;

                    const confirmBtn = document.querySelector('.confirm-button');
                    if (confirmBtn) {
                        confirmBtn.classList.remove('hidden');
                    }
                } else {
                    textSection.innerHTML = `<p style="color: red; padding: 20px;">Hata: ${result.message || 'Veri okunamadı'}</p>`;
                }
            })
            .catch(err => {
                console.error("Analiz Hatası:", err);
                textSection.innerHTML = `<p style="color: red; padding: 20px;">Sunucu ile iletişim kurulamadı!</p>`;
            });
    }
});

confirmBtn.addEventListener('click', function () {
    const file = fileInput.files[0];

    const formData = new FormData();
    formData.append('file', file);
    formData.append('receipt_data', JSON.stringify(currentExtractData));

    fetch('/api/confirm-receipt', {
        method: 'POST',
        body: formData
    })
        .then(response => response.json())
        .then(res => {
            if (res.status === 'success') {
                alert("Fiş verileri veritabanına kaydedildi.");
                location.reload();
            } else {
                alert("Hata: " + (res.message || "Bir hata oluştu"));
            }
        })
        .catch(err => {
            console.error("Hata:", err);
            alert("Kayıt sırasında bir hata oluştu.");
        });
});

document.querySelector('.image-section').addEventListener('click', function (e) {
    if (e.target.tagName === 'IMG') {
        e.target.classList.toggle('zoomed');
    }
});

function loadHistoryReceipts() {
    fetch('/api/receipts')
        .then(res => res.json())
        .then(result => {
            if (result.status === 'success' && result.receipts) {
                allReceipts = result.receipts;
                currentPage = 1;
                renderReceiptsTable();
            }
        })
}

function renderReceiptsTable() {
    const tableBody = document.getElementById('receipts-table-body');
    if (!tableBody) return;

    tableBody.innerHTML = '';

    if (allReceipts.length === 0) {
        tableBody.innerHTML = `<tr><td colspan="3" style="text-align:center; padding: 20px; color: #94a3b8;">Henüz kaydedilmiş fiş bulunmuyor.</td></tr>`;
        renderPaginationControls();
        return;
    }

    const startIndex = (currentPage - 1) * itemsPerPage;
    const endIndex = startIndex + itemsPerPage;
    const pageReceipts = allReceipts.slice(startIndex, endIndex);
    pageReceipts.forEach(r => {
        const row = document.createElement('tr');
        row.style.cursor = 'pointer';
        const dateStr = r.created_at ? new Date(r.created_at).toLocaleDateString('tr-TR') : (r.receipt_date || '-');

        row.innerHTML = `
            <td style="font-weight: 600;" title="${r.company_name || 'Bilinmeyen Mağaza'}">${r.company_name || 'Bilinmeyen Mağaza'}</td>
            <td>${dateStr}</td>
            <td>
                <img src="/${r.image_path}" class="receipt-img-thumb" alt="Fiş Görseli" title="Görseli İncele" onclick="window.open('/${r.image_path}', '_blank')">
            </td>
        `;
        row.addEventListener('click', function () {
            openReceiptModal(r.id);
        });
        tableBody.appendChild(row);
    });
    renderPaginationControls();
}

function renderPaginationControls() {
    const paginationContainer = document.getElementById('pagination-controls');
    if (!paginationContainer) return;
    paginationContainer.innerHTML = '';
    const totalPages = Math.ceil(allReceipts.length / itemsPerPage);
    if (totalPages <= 1) return;
    for (let i = 1; i <= totalPages; i++) {
        const btn = document.createElement('button');
        btn.className = `page-btn ${i === currentPage ? 'active' : ''}`;
        btn.textContent = i;
        btn.addEventListener('click', function () {
            currentPage = i;
            renderReceiptsTable();
        });
        paginationContainer.appendChild(btn);
    }
}

navGecmis.addEventListener('click', function () {
    gecmisPage.classList.remove('hidden');
    dashboardPage.classList.add('hidden');
    loadHistoryReceipts();
});

function openReceiptModal(receiptId) {
    const modal = document.getElementById('receipt-modal');
    if (!modal) return;

    fetch(`/api/receipt/${receiptId}`)
        .then(res => res.json())
        .then(result => {
            if (result.status === 'success') {
                const r = result.receipt;
                const items = result.items || [];

                const currSymbol = r.currency_unit || '₺';
                document.querySelectorAll('.modal-currency').forEach(el => el.textContent = currSymbol);

                document.getElementById('modal-receipt-img').src = '/' + r.image_path;
                document.getElementById('modal-company-name').textContent = r.company_name || 'Bilinmeyen Mağaza';
                document.getElementById('modal-date').textContent = r.receipt_date || '-';
                document.getElementById('modal-receipt-no').textContent = r.receipt_no || '-';
                document.getElementById('modal-tax').textContent = r.total_tax ? r.total_tax.toFixed(2) : '0.00';
                document.getElementById('modal-total').textContent = r.total_amount ? r.total_amount.toFixed(2) : '0.00';

                const itemsBody = document.getElementById('modal-items-body');
                itemsBody.innerHTML = '';

                if (items.length === 0) {
                    itemsBody.innerHTML = `<tr><td colspan="3" style="text-align:center; color:#94a3b8; padding: 15px;">Ürün detayı bulunmuyor.</td></tr>`;
                } else {
                    items.forEach(item => {
                        const tr = document.createElement('tr');
                        tr.innerHTML = `
                            <td>${item.product_name || '-'}</td>
                            <td>%${item.unit_vat !== null ? item.unit_vat : '-'}</td>
                            <td style="font-weight:600;">${item.unit_price ? item.unit_price.toFixed(2) : '0.00'} ${currSymbol}</td>
                        `;
                        itemsBody.appendChild(tr);
                    });
                }

                modal.classList.remove('hidden');
            }
        })
        .catch(err => console.error("Fiş detayı çekilemedi:", err));
}

document.getElementById('modal-close')?.addEventListener('click', function () {
    document.getElementById('receipt-modal').classList.add('hidden');
});

document.getElementById('receipt-modal')?.addEventListener('click', function (e) {
    if (e.target === this) {
        this.classList.add('hidden');
    }
});
