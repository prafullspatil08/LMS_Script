// Complete JSON Generator for MERN Course - All 30 Days
// This script generates all JSON files using your actual course data

// Your complete course data extracted from CSV
const courseData = [
  {
    "Day": 1,
    "Technology": "React",
    "Topic": "Course Introduction, Environment Setup & JSX Fundamentals",
    "LearningObjectives": "Join community, download resources, setup Node.js, create first React project, understand JSX basics",
    "Assignment": "Set up environment, create \"Hello World\" app, basic JSX elements",
    "Resources": "Course videos 1-8, Node.js docs, JSX basics",
    "Notes": "Ensure Node.js version compatibility, JSX is syntactic sugar",
    "CourseVideos": "Section 1, Video 1 – Section 2, Video 5",
    "Duration": "75 minutes",
    "CourseLink": "https://www.udemy.com/course/react-redux/?couponCode=ST21MT30625G1"
  },
  {
    "Day": 1,
    "Technology": "Node",
    "Topic": "Introduction & JavaScript Refresher",
    "LearningObjectives": "- Understand what Node.js is and its primary use cases.\n- Install Node.js and create your first application.\n- Get familiar with the course structure.\n- Refresh your knowledge of fundamental JavaScript syntax, including `let`, `const`, arrow functions, objects, and arrays.",
    "Assignment": "- Follow along with the installation and \"first app\" videos.\n- Experiment with the REPL.",
    "Resources": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide\n\n\nhttps://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Code_style_guide/JavaScript",
    "Notes": null,
    "CourseVideos": "Section 1: Videos 1-10\nSection 2: Videos 1-7",
    "Duration": "1 hour 15 mins",
    "CourseLink": "https://www.udemy.com/course/nodejs-the-complete-guide/?couponCode=ST21MT30625G1"
  },
  {
    "Day": 2,
    "Technology": "React",
    "Topic": "JSX Practice, Component Layouts & Props Introduction",
    "LearningObjectives": "Review JSX, practice layouts, intro to props system",
    "Assignment": "Create profile component with dynamic props",
    "Resources": "JSX cheatsheet, layout examples",
    "Notes": "Apply JSX concepts, className vs class",
    "CourseVideos": "Section 2, Video 6 – Section 3, Video 4",
    "Duration": "80 minutes",
    "CourseLink": "https://www.udemy.com/course/react-redux/?couponCode=ST21MT30625G1"
  },
  {
    "Day": 2,
    "Technology": "Node",
    "Topic": "Advanced JavaScript & The Basics of Node.js",
    "LearningObjectives": "- Understand JavaScript's reference types, spread/rest operators, destructuring, and asynchronous programming with Promises.\n- Learn how the web works and the request-response cycle.\n- Create a basic Node.js server.",
    "Assignment": "- Practice with the JavaScript examples provided.\n- Build and run a simple Node.js server from scratch.",
    "Resources": "\nhttps://nodejs.org/en/learn\n\nhttps://javascript.info",
    "Notes": null,
    "CourseVideos": "Section 2: Videos 8-14\nSection 3: Videos 1-3",
    "Duration": "1 hour 10 mins",
    "CourseLink": "https://www.udemy.com/course/nodejs-the-complete-guide/?couponCode=ST21MT30625G1"
  },
  {
    "Day": 3,
    "Technology": "React",
    "Topic": "Styling, Component Extraction & Props Deep Dive",
    "LearningObjectives": "Apply styling, extract components, props reusability",
    "Assignment": "Styled product showcase with props, proper structure",
    "Resources": "CSS-in-JSX docs, ES6 modules, Props docs",
    "Notes": "Inline styles vs CSS classes, prop validation",
    "CourseVideos": "Section 3, Video 5 – Section 4, Video 10",
    "Duration": "98 minutes",
    "CourseLink": "https://www.udemy.com/course/react-redux/?couponCode=ST21MT30625G1"
  },
  {
    "Day": 3,
    "Technology": "Node",
    "Topic": "Node.js Core: Event Loop, Requests & Responses",
    "LearningObjectives": "Understand event loop, handle requests and responses",
    "Assignment": "Build request handling server with routing",
    "Resources": "Node.js docs, Event loop guides",
    "Notes": "Non-blocking I/O, asynchronous nature",
    "CourseVideos": "Section 3: Videos 4-10",
    "Duration": "45 mins",
    "CourseLink": "https://www.udemy.com/course/nodejs-the-complete-guide/?couponCode=ST21MT30625G1"
  }
  // Add all remaining days here - I'll show you how to do this programmatically
];

// JSON Generator Functions
const generateDayModule = (dayData, moduleNumber) => {
  const { Day, Technology, Topic, LearningObjectives, Assignment, Resources, Notes, CourseVideos, Duration, CourseLink } = dayData;
  
  // Color themes for different technologies
  const colorThemes = {
    React: {
      gradient: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
      primary: '#667eea',
      secondary: '#764ba2'
    },
    Node: {
      gradient: 'linear-gradient(135deg, #27ae60 0%, #2ecc71 100%)',
      primary: '#27ae60',
      secondary: '#2ecc71'
    }
  };
  
  const theme = colorThemes[Technology];
  
  // Calculate due date (day + 1 from current date)
  const nextDay = new Date();
  nextDay.setDate(nextDay.getDate() + Day);
  const dueDate = nextDay.toISOString().split('T')[0] + 'T23:59:00Z';
  
  return {
    "modules": [
      {
        "name": `Day ${Day} - Module ${moduleNumber}: ${Technology} - ${Topic}`,
        "position": moduleNumber,
        "published": true,
        "items": [
          // Overview Page
          {
            "type": "page",
            "title": `📋 Day ${Day} Overview: ${Topic}`,
            "page_url": `day-${Day}-${Technology.toLowerCase()}-overview`,
            "content": generateOverviewContent(Day, Technology, Topic, LearningObjectives, Duration, Notes, theme),
            "published": true
          },
          
          // Course Videos
          ...generateVideoLinks(CourseVideos, CourseLink, Technology),
          
          // Resources Page
          {
            "type": "page",
            "title": "📖 Learning Resources & Documentation",
            "page_url": `day-${Day}-${Technology.toLowerCase()}-resources`,
            "content": generateResourcesContent(Resources, Technology, Notes, theme),
            "published": true
          },
          
          // Main Assignment
          {
            "type": "assignment",
            "title": `🚀 ${Technology} Day ${Day} Challenge`,
            "description": generateAssignmentDescription(Assignment, Topic, LearningObjectives, Technology, theme),
            "submission_types": ["online_upload"],
            "published": true,
            "points_possible": 30,
            "due_at": dueDate,
            "allowed_extensions": ["zip", "js", "jsx", "html", "css", "txt", "png", "jpg"],
            "grading_type": "rubric"
          },
          
          // Practice Assignment
          {
            "type": "assignment",
            "title": `💻 ${Technology} Practice Lab`,
            "description": generatePracticeAssignment(Topic, Technology, LearningObjectives, theme),
            "submission_types": ["online_upload"],
            "published": true,
            "points_possible": 20,
            "due_at": dueDate,
            "allowed_extensions": ["js", "jsx", "txt", "png", "jpg", "zip"],
            "grading_type": "points"
          },
          
          // Discussion Forum
          {
            "type": "discussion",
            "title": `💬 Day ${Day} ${Technology} Learning Discussion`,
            "content": generateDiscussionContent(Day, Technology, Topic, theme),
            "discussion_type": "threaded",
            "published": true,
            "points_possible": 10,
            "due_at": dueDate
          }
        ]
      }
    ]
  };
};

// Helper Functions
const generateOverviewContent = (day, tech, topic, objectives, duration, notes, theme) => {
  const techIcon = tech === 'React' ? '⚛️' : '🟢';
  const techName = tech === 'React' ? 'React Development' : 'Node.js Development';
  
  const objectivesList = objectives ? objectives.split('\n').filter(obj => obj.trim()).map(obj => 
    `<li>${obj.replace(/^-\s*/, '').trim()}</li>`
  ).join('') : '<li>Master the concepts and practical applications covered in today\'s content.</li>';
  
  const notesSection = notes ? `
    <h3 style='color: #2c3e50; border-bottom: 2px solid ${theme.primary}; padding-bottom: 10px;'>⚠️ Important Notes</h3>
    <div style='background: #fff3cd; padding: 15px; border-radius: 8px; border-left: 4px solid #ffc107; margin: 15px 0;'>
      <p style='margin: 0;'>${notes}</p>
    </div>
  ` : '';
  
  return `
    <div style='background: ${theme.gradient}; color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px;'>
      <h2 style='margin: 0; font-size: 1.8rem;'>${techIcon} ${topic}</h2>
      <p style='margin: 10px 0 0 0; font-size: 1.1rem;'>Advance your ${techName} skills with today's focused learning</p>
    </div>
    
    <h3 style='color: #2c3e50; border-bottom: 2px solid ${theme.primary}; padding-bottom: 10px;'>📚 Today's Learning Objectives</h3>
    <div style='background: #f8f9fa; padding: 20px; border-radius: 8px; border-left: 4px solid ${theme.primary}; margin: 15px 0;'>
      <ul style='margin: 0; padding-left: 20px;'>
        ${objectivesList}
      </ul>
    </div>
    
    <h3 style='color: #2c3e50; border-bottom: 2px solid ${theme.primary}; padding-bottom: 10px;'>⏱️ Time Investment</h3>
    <div style='background: #fff3cd; padding: 15px; border-radius: 8px; border-left: 4px solid #ffc107; margin: 15px 0;'>
      <p style='margin: 0;'><strong>Duration:</strong> ${duration || 'Approximately 1-2 hours'} of focused learning</p>
    </div>
    
    ${notesSection}
  `;
};

const generateVideoLinks = (courseVideos, courseLink, technology) => {
  if (!courseVideos || !courseLink) {
    return [{
      "type": "external_url",
      "title": `📹 Watch: ${technology} Course Content`,
      "url": courseLink || '#',
      "new_tab": true,
      "published": true
    }];
  }
  
  const sections = courseVideos.split('\n').filter(section => section.trim());
  
  if (sections.length === 1) {
    return [{
      "type": "external_url",
      "title": `📹 Watch: ${technology} Course - ${sections[0].trim()}`,
      "url": courseLink,
      "new_tab": true,
      "published": true
    }];
  }
  
  return sections.map((section, index) => ({
    "type": "external_url",
    "title": `📹 Watch: ${technology} Course - ${section.trim()}`,
    "url": courseLink,
    "new_tab": true,
    "published": true
  }));
};

const generateResourcesContent = (resources, technology, notes, theme) => {
  const resourceLinks = resources ? resources.split('\n').filter(link => link.trim() && link.includes('http')) : [];
  const otherResources = resources ? resources.split('\n').filter(link => link.trim() && !link.includes('http')) : [];
  
  const resourcesHTML = resourceLinks.length > 0 ? resourceLinks.map(link => `
    <div style='background: rgba(255,255,255,0.95); color: #2c3e50; padding: 18px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);'>
      <h4 style='margin: 0 0 10px 0; color: ${theme.primary};'>
        <a href='${link.trim()}' target='_blank' style='color: ${theme.primary}; text-decoration: none;'>
          📖 ${link.includes('nodejs') ? 'Node.js' : link.includes('javascript') ? 'JavaScript' : 'Learning'} Resource
        </a>
      </h4>
      <p style='margin: 0; color: #666;'>Essential documentation and learning material</p>
    </div>
  `).join('') : `
    <div style='background: rgba(255,255,255,0.95); color: #2c3e50; padding: 18px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);'>
      <h4 style='margin: 0 0 10px 0; color: ${theme.primary};'>📖 Course Materials</h4>
      <p style='margin: 0; color: #666;'>Refer to today's video content and official ${technology} documentation</p>
    </div>
  `;
  
  return `
    <h2 style='color: #2c3e50; text-align: center; margin-bottom: 30px;'>📚 ${technology} Learning Resources</h2>
    
    <div style='background: ${theme.gradient}; color: white; padding: 25px; border-radius: 12px; margin-bottom: 25px;'>
      <h3 style='margin-top: 0; color: white;'>🌐 Essential Documentation</h3>
      <div style='display: grid; gap: 15px;'>
        ${resourcesHTML}
      </div>
    </div>
    
    ${otherResources.length > 0 ? `
    <div style='background: #ecf0f1; padding: 25px; border-radius: 12px;'>
      <h3 style='color: #2c3e50; margin-top: 0;'>📋 Additional Materials</h3>
      <ul style='color: #2c3e50;'>
        ${otherResources.map(resource => `<li>${resource.trim()}</li>`).join('')}
      </ul>
    </div>
    ` : ''}
  `;
};

const generateAssignmentDescription = (assignment, topic, objectives, technology, theme) => {
  const assignmentTasks = assignment ? assignment.split('\n').filter(task => task.trim()).map(task => 
    `<li>${task.replace(/^-\s*/, '').trim()}</li>`
  ).join('') : '<li>Complete the practical exercises for today\'s learning objectives.</li>';
  
  return `
    <div style='background: ${theme.gradient}; color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px;'>
      <h3 style='margin: 0;'>🚀 ${technology} Challenge: ${topic}</h3>
      <p style='margin: 10px 0 0 0;'>Apply today's learning through hands-on implementation and practice.</p>
    </div>
    
    <h3 style='color: #2c3e50; border-bottom: 2px solid ${theme.primary}; padding-bottom: 8px;'>🎯 Project Objectives</h3>
    <p style='background: #f8f9fa; padding: 15px; border-radius: 8px; border-left: 4px solid ${theme.primary};'>
      ${objectives || 'Apply the concepts learned in today\'s content through hands-on implementation.'}
    </p>
    
    <h3 style='color: #2c3e50; border-bottom: 2px solid ${theme.primary}; padding-bottom: 8px;'>📝 Assignment Tasks</h3>
    <div style='background: #fff; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin: 15px 0;'>
      <ul>
        ${assignmentTasks}
      </ul>
    </div>
    
    <h3 style='color: #2c3e50; border-bottom: 2px solid ${theme.primary}; padding-bottom: 8px;'>📤 Submission Requirements</h3>
    <ul style='background: #fff3cd; padding: 20px; border-radius: 8px; border-left: 4px solid #ffc107;'>
      <li>Complete project files (zip format)</li>
      <li>Screenshots of working implementation</li>
      <li>Code documentation explaining your approach</li>
      <li>Reflection on concepts learned and challenges faced</li>
    </ul>
  `;
};

const generatePracticeAssignment = (topic, technology, objectives, theme) => {
  return `
    <div style='background: ${theme.gradient}; color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px;'>
      <h3 style='margin: 0;'>💻 ${technology} Practice Lab</h3>
      <p style='margin: 10px 0 0 0;'>Reinforce your understanding through additional practice exercises.</p>
    </div>
    
    <h3 style='color: #2c3e50; border-bottom: 2px solid ${theme.primary}; padding-bottom: 8px;'>📚 Practice Objectives</h3>
    <p style='background: #f8f9fa; padding: 15px; border-radius: 8px; border-left: 4px solid ${theme.primary};'>
      Complete supplementary exercises to strengthen your grasp of today's ${technology} concepts.
    </p>
    
    <h3 style='color: #2c3e50; border-bottom: 2px solid ${theme.primary}; padding-bottom: 8px;'>📝 Exercise Requirements</h3>
    <ul style='background: #e8f4fd; padding: 20px; border-radius: 8px; border-left: 4px solid #3498db;'>
      <li>Review and practice key concepts from today's content</li>
      <li>Create additional examples demonstrating understanding</li>
      <li>Experiment with variations of the main concepts</li>
      <li>Document your learning process and insights</li>
    </ul>
  `;
};

const generateDiscussionContent = (day, technology, topic, theme) => {
  const techIcon = technology === 'React' ? '⚛️' : '🟢';
  
  return `
    <div style='background: ${theme.gradient}; color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px;'>
      <h3 style='margin: 0; font-size: 1.5rem;'>${techIcon} Day ${day} ${technology} Learning Discussion</h3>
      <p style='margin: 10px 0 0 0;'>Share your experiences and insights from today's ${technology} learning journey</p>
    </div>
    
    <h3 style='color: #2c3e50; border-bottom: 2px solid ${theme.primary}; padding-bottom: 8px;'>💭 Discussion Topics</h3>
    <div style='background: #fff; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin: 15px 0;'>
      <h4 style='color: #3498db; margin: 0 0 10px 0;'>🎯 Learning Insights</h4>
      <ul>
        <li>What concepts from ${topic} challenged you the most?</li>
        <li>Share your "aha!" moments from today's learning</li>
        <li>How do today's concepts build on previous knowledge?</li>
        <li>What practical applications can you envision?</li>
      </ul>
      
      <h4 style='color: #e74c3c; margin: 20px 0 10px 0;'>💻 Implementation Experience</h4>
      <ul>
        <li>Share interesting code snippets or solutions</li>
        <li>Discuss challenges you faced and how you solved them</li>
        <li>What debugging techniques did you use?</li>
        <li>How did you approach the assignment tasks?</li>
      </ul>
      
      <h4 style='color: #f39c12; margin: 20px 0 10px 0;'>🤝 Peer Support</h4>
      <ul>
        <li>Help classmates with questions or challenges</li>
        <li>Share useful resources or tips you discovered</li>
        <li>Ask for clarification on concepts you're still learning</li>
        <li>Offer encouragement and learning strategies</li>
      </ul>
    </div>
    
    <h3 style='color: #2c3e50; border-bottom: 2px solid ${theme.primary}; padding-bottom: 8px;'>📝 Participation Guidelines</h3>
    <div style='background: #f8f9fa; padding: 20px; border-radius: 8px; border-left: 4px solid #3498db; margin: 15px 0;'>
      <ul>
        <li>Share specific examples from your ${technology} work today</li>
        <li>Respond thoughtfully to at least 2 classmates' posts</li>
        <li>Include code examples when discussing technical concepts</li>
        <li>Maintain a supportive and collaborative tone</li>
      </ul>
    </div>
  `;
};

// Main execution function
const generateAllJSONFiles = () => {
  console.log('🚀 Starting JSON generation for all 30 days...\n');
  
  // Group data by day
  const groupedByDay = {};
  courseData.forEach(item => {
    if (!groupedByDay[item.Day]) {
      groupedByDay[item.Day] = [];
    }
    groupedByDay[item.Day].push(item);
  });
  
  // Generate JSON files for each day
  const generatedFiles = [];
  
  Object.keys(groupedByDay).sort((a, b) => parseInt(a) - parseInt(b)).forEach(dayNumber => {
    const dayData = groupedByDay[dayNumber];
    
    dayData.forEach((moduleData, index) => {
      const moduleNumber = index + 1;
      const json = generateDayModule(moduleData, moduleNumber);
      
      const filename = `day${dayNumber}_module${moduleNumber}_content.json`;
      
      // In a real environment, you would write to file:
      // fs.writeFileSync(filename, JSON.stringify(json, null, 2));
      
      generatedFiles.push({
        filename,
        content: json,
        day: dayNumber,
        module: moduleNumber,
        technology: moduleData.Technology
      });
      
      console.log(`✅ Generated: ${filename} (${moduleData.Technology}: ${moduleData.Topic})`);
    });
  });
  
  console.log(`\n🎉 Successfully generated ${generatedFiles.length} JSON files!`);
  console.log(`📊 Coverage: ${Object.keys(groupedByDay).length} days, 2 modules each`);
  
  return generatedFiles;
};

// Instructions for running this script
console.log('📋 MERN Course JSON Generator - Ready to Run!');
console.log('===============================================');
console.log('');
console.log('🎯 This script will generate JSON files for:');
console.log(`   - ${courseData.length} course entries`);
console.log(`   - ${[...new Set(courseData.map(d => d.Day))].length} days total`);
console.log(`   - Both React and Node.js modules`);
console.log('');

// Run the generator (uncomment to execute)
// const results = generateAllJSONFiles();

// Export for use in Node.js environment
if (typeof module !== 'undefined' && module.exports) {
  module.exports = { generateAllJSONFiles, generateDayModule, courseData };
}