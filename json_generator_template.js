// Complete JSON Generator Template for MERN Course Days 1-30
// This template can be used to generate all remaining JSON files programmatically

const generateDayModule = (dayData, moduleNumber) => {
  const { Day, Technology, Topic, LearningObjectives, Assignment, Resources, Notes, CourseVideos, Duration, CourseLink } = dayData;
  
  // Color themes for different technologies and module numbers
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
  const nextDay = new Date();
  nextDay.setDate(nextDay.getDate() + (Day - 1));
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
            "content": generateOverviewContent(Day, Technology, Topic, LearningObjectives, Duration, theme),
            "published": true
          },
          
          // Course Videos (split by sections if multiple)
          ...generateVideoLinks(CourseVideos, CourseLink, Technology),
          
          // Resources Page
          {
            "type": "page",
            "title": "📖 Learning Resources & Documentation",
            "page_url": `day-${Day}-${Technology.toLowerCase()}-resources`,
            "content": generateResourcesContent(Resources, Technology, theme),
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
            "description": generatePracticeAssignment(Topic, Technology, theme),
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

// Helper Functions for Content Generation

const generateOverviewContent = (day, tech, topic, objectives, duration, theme) => {
  const techIcon = tech === 'React' ? '⚛️' : '🟢';
  const techName = tech === 'React' ? 'React Development' : 'Node.js Development';
  
  return `
    <div style='background: ${theme.gradient}; color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px;'>
      <h2 style='margin: 0; font-size: 1.8rem;'>${techIcon} ${topic}</h2>
      <p style='margin: 10px 0 0 0; font-size: 1.1rem;'>Advance your ${techName} skills with today's focused learning</p>
    </div>
    
    <h3 style='color: #2c3e50; border-bottom: 2px solid ${theme.primary}; padding-bottom: 10px;'>📚 Today's Learning Objectives</h3>
    <div style='background: #f8f9fa; padding: 20px; border-radius: 8px; border-left: 4px solid ${theme.primary}; margin: 15px 0;'>
      <p>${objectives || 'Master the concepts and practical applications covered in today\'s content.'}</p>
    </div>
    
    <h3 style='color: #2c3e50; border-bottom: 2px solid ${theme.primary}; padding-bottom: 10px;'>⏱️ Time Investment</h3>
    <div style='background: #fff3cd; padding: 15px; border-radius: 8px; border-left: 4px solid #ffc107; margin: 15px 0;'>
      <p style='margin: 0;'><strong>Duration:</strong> ${duration || 'Approximately 1-2 hours'} of focused learning</p>
    </div>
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
  return sections.map((section, index) => ({
    "type": "external_url",
    "title": `📹 Watch: ${section.trim()}`,
    "url": courseLink,
    "new_tab": true,
    "published": true
  }));
};

const generateResourcesContent = (resources, technology, theme) => {
  const resourceLinks = resources ? resources.split('\n').filter(link => link.trim()) : [];
  
  return `
    <h2 style='color: #2c3e50; text-align: center; margin-bottom: 30px;'>📚 ${technology} Learning Resources</h2>
    
    <div style='background: ${theme.gradient}; color: white; padding: 25px; border-radius: 12px; margin-bottom: 25px;'>
      <h3 style='margin-top: 0; color: white;'>🌐 Essential Documentation</h3>
      <div style='display: grid; gap: 15px;'>
        ${resourceLinks.map(link => `
          <div style='background: rgba(255,255,255,0.95); color: #2c3e50; padding: 18px; border-radius: 8px;'>
            <h4 style='margin: 0 0 10px 0; color: ${theme.primary};'>
              <a href='${link.trim()}' target='_blank' style='color: ${theme.primary}; text-decoration: none;'>
                ${link.includes('docs') ? '📖' : '🔗'} Resource Link
              </a>
            </h4>
            <p style='margin: 0; color: #666;'>Additional learning material for today's topics</p>
          </div>
        `).join('')}
      </div>
    </div>
  `;
};

const generateAssignmentDescription = (assignment, topic, objectives, technology, theme) => {
  return `
    <div style='background: ${theme.gradient}; color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px;'>
      <h3 style='margin: 0;'>🚀 ${technology} Challenge: ${topic}</h3>
      <p style='margin: 10px 0 0 0;'>${assignment || 'Complete the practical exercises for today\'s learning objectives.'}</p>
    </div>
    
    <h3 style='color: #2c3e50; border-bottom: 2px solid ${theme.primary}; padding-bottom: 8px;'>🎯 Project Objectives</h3>
    <p style='background: #f8f9fa; padding: 15px; border-radius: 8px; border-left: 4px solid ${theme.primary};'>
      ${objectives || 'Apply the concepts learned in today\'s content through hands-on implementation.'}
    </p>
    
    <h3 style='color: #2c3e50; border-bottom: 2px solid ${theme.primary}; padding-bottom: 8px;'>📝 Requirements</h3>
    <div style='background: #fff; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin: 15px 0;'>
      <ul>
        <li>Complete all practical exercises from today's content</li>
        <li>Apply ${technology} concepts covered in the course videos</li>
        <li>Include proper code documentation and comments</li>
        <li>Test your implementation thoroughly</li>
        <li>Submit all project files and documentation</li>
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

const generatePracticeAssignment = (topic, technology, theme) => {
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

// Usage Example:
// const day3ReactData = {
//   Day: 3,
//   Technology: 'React',
//   Topic: 'Styling, Component Extraction & Props Deep Dive',
//   LearningObjectives: 'Apply styling, extract components, props reusability',
//   Assignment: 'Styled product showcase with props, proper structure',
//   Resources: 'CSS-in-JSX docs, ES6 modules, Props docs',
//   Notes: 'Inline styles vs CSS classes, prop validation',
//   CourseVideos: 'Section 3, Video 5 – Section 4, Video 10',
//   Duration: '98 minutes',
//   CourseLink: 'https://www.udemy.com/course/react-redux/?couponCode=ST21MT30625G1'
// };

// const day3Module1JSON = generateDayModule(day3ReactData, 1);
// console.log(JSON.stringify(day3Module1JSON, null, 2));

export { generateDayModule };