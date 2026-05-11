// Batch JSON Generator for All 30 Days MERN Course
// Run this script to generate all JSON files at once

const fs = require('fs');
const path = require('path');

// Sample data structure based on your CSV
const courseData = [
  // Day 3 Data
  {
    Day: 3,
    Technology: 'React',
    Topic: 'Styling, Component Extraction & Props Deep Dive',
    LearningObjectives: 'Apply styling, extract components, props reusability',
    Assignment: 'Styled product showcase with props, proper structure',
    Resources: 'CSS-in-JSX docs, ES6 modules, Props docs',
    Notes: 'Inline styles vs CSS classes, prop validation',
    CourseVideos: 'Section 3, Video 5 – Section 4, Video 10',
    Duration: '98 minutes',
    CourseLink: 'https://www.udemy.com/course/react-redux/?couponCode=ST21MT30625G1'
  },
  {
    Day: 3,
    Technology: 'Node',
    Topic: 'Node.js Core: Event Loop, Requests & Responses',
    LearningObjectives: 'Understand event loop, handle requests and responses',
    Assignment: 'Build request handling server with routing',
    Resources: 'Node.js docs, Event loop guides',
    Notes: 'Non-blocking I/O, asynchronous nature',
    CourseVideos: 'Section 3: Videos 4-10',
    Duration: '45 mins',
    CourseLink: 'https://www.udemy.com/course/nodejs-the-complete-guide/?couponCode=ST21MT30625G1'
  },
  // Add more days here...
];

// Import the generator function (you'll need to adapt this based on your setup)
const { generateDayModule } = require('./json-generator-template');

// Output directory for JSON files
const OUTPUT_DIR = './generated-json-files';

// Create output directory if it doesn't exist
if (!fs.existsSync(OUTPUT_DIR)) {
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
}

// Function to generate all JSON files
const generateAllJSONFiles = (data) => {
  const groupedByDay = {};
  
  // Group data by day
  data.forEach(item => {
    if (!groupedByDay[item.Day]) {
      groupedByDay[item.Day] = [];
    }
    groupedByDay[item.Day].push(item);
  });
  
  // Generate JSON files for each day
  Object.keys(groupedByDay).forEach(dayNumber => {
    const dayData = groupedByDay[dayNumber];
    
    dayData.forEach((moduleData, index) => {
      const moduleNumber = index + 1;
      const json = generateDayModule(moduleData, moduleNumber);
      
      const filename = `day${dayNumber}_module${moduleNumber}_content.json`;
      const filepath = path.join(OUTPUT_DIR, filename);
      
      fs.writeFileSync(filepath, JSON.stringify(json, null, 2));
      console.log(`✅ Generated: ${filename}`);
    });
  });
  
  console.log(`\n🎉 Generated JSON files for ${Object.keys(groupedByDay).length} days!`);
};

// Instructions for using this script
console.log('📋 MERN Course JSON Generator');
console.log('===============================');
console.log('');
console.log('To use this script:');
console.log('1. Update the courseData array with your complete CSV data');
console.log('2. Ensure the generateDayModule function is available');
console.log('3. Run: node batch-json-generator.js');
console.log('4. Check the generated-json-files directory for output');
console.log('');
console.log('Current sample data includes:', courseData.length, 'entries');

// Uncomment this line to run the generator with sample data
// generateAllJSONFiles(courseData);

module.exports = { generateAllJSONFiles };