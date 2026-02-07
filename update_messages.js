
const fs = require('fs');
const path = require('path');

const filePath = path.join(__dirname, 'messages.json');

try {
    const content = fs.readFileSync(filePath, 'utf8');
    const newContent = content.replace(/Khushi/g, 'Roshini').replace(/khushi/g, 'roshini');
    fs.writeFileSync(filePath, newContent, 'utf8');
    console.log('Successfully replaced Khushi with Roshini in messages.json');
} catch (err) {
    console.error('Error:', err);
}
