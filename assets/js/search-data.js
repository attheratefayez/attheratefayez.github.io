// get the ninja-keys element
const ninja = document.querySelector('ninja-keys');

// add the home and posts menu items
ninja.data = [{
    id: "nav-about",
    title: "about",
    section: "Navigation",
    handler: () => {
      window.location.href = "/";
    },
  },{id: "nav-blog",
          title: "blog",
          description: "",
          section: "Navigation",
          handler: () => {
            window.location.href = "/blog/";
          },
        },{id: "nav-projects",
          title: "Projects",
          description: "Refer to Github to see all the projects",
          section: "Navigation",
          handler: () => {
            window.location.href = "/projects/";
          },
        },{id: "nav-repositories",
          title: "repositories",
          description: "",
          section: "Navigation",
          handler: () => {
            window.location.href = "/repositories/";
          },
        },{id: "nav-resume",
          title: "resume",
          description: "",
          section: "Navigation",
          handler: () => {
            window.location.href = "/https:/registry.jsonresume.org/attheratefayez";
          },
        },{id: "nav-gallery",
          title: "gallery",
          description: "Photos from my work, the lab and my workspace.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/gallery/";
          },
        },{id: "post-std-string-and-std-string-view-in-cpp",
        
          title: "std::string and std::string_view in cpp",
        
        description: "A brief discussion on c-style string, std::string, std::string_view and Short String Optimization (SSO)",
        section: "Posts",
        handler: () => {
          
            window.location.href = "/blog/2025/strings-in-cpp/";
          
        },
      },{id: "post-elf-and-stuffs",
        
          title: "ELF and Stuffs",
        
        description: "ELF and Related Tools",
        section: "Posts",
        handler: () => {
          
            window.location.href = "/blog/2025/elf-and-stuffs/";
          
        },
      },{id: "post-constraints-and-concepts-in-c",
        
          title: "Constraints and Concepts in C++",
        
        description: "A basic discussion on Concepts in C++",
        section: "Posts",
        handler: () => {
          
            window.location.href = "/blog/2025/concepts-in-cpp/";
          
        },
      },{id: "post-demystifying-dds",
        
          title: "Demystifying DDS",
        
        description: "A very rough explaination of how DDS works.",
        section: "Posts",
        handler: () => {
          
            window.location.href = "/blog/2024/dds-ros/";
          
        },
      },{id: "books-the-godfather",
          title: 'The Godfather',
          description: "",
          section: "Books",handler: () => {
              window.location.href = "/books/the_godfather/";
            },},{id: "news-a-simple-inline-announcement",
          title: 'A simple inline announcement.',
          description: "",
          section: "News",},{id: "news-a-long-announcement-with-details",
          title: 'A long announcement with details',
          description: "",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_2/";
            },},{id: "news-a-simple-inline-announcement-with-markdown-emoji-sparkles-smile",
          title: 'A simple inline announcement with Markdown emoji! :sparkles: :smile:',
          description: "",
          section: "News",},{id: "projects-drawing-with-fourier-series",
          title: 'Drawing with Fourier Series',
          description: "Signal decomposition and reconstruction using DFT and Complex Fourier Series.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/1_drawing_with_fourier_series/";
            },},{id: "projects-path-sync",
          title: 'Path Sync',
          description: "A C++20/Qt6 tool to run, visualize and benchmark 17 single-agent, multi-agent and multi-objective path planners.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/1_path_sync/";
            },},{id: "projects-sqlite-client",
          title: 'SQLite Client',
          description: "A PyQt6 database client with ER diagrams, Docker volume support and an AI chat assistant.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/1_sqlite_client/";
            },},{id: "projects-ur5e-path-tracking-control",
          title: 'UR5e Path-Tracking Control',
          description: "Ongoing research project. Details are private for now.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/1_ur5e_path_tracking/";
            },},{id: "projects-guessdigitnn",
          title: 'GuessDigitNN',
          description: "A simple app that tries to guess what number is drawn on the canvas. Under the hood is a CNN trained on MNIST dataset.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/2_guessDigitNN/";
            },},{id: "projects-kernelbot-autonomous-mobile-robot",
          title: 'KernelBot: Autonomous Mobile Robot',
          description: "A 4-wheel mecanum AMR that navigates an office on its own, from motor firmware to navigation.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/2_kernelbot/";
            },},{id: "projects-real-time-signal-analysis",
          title: 'Real-Time Signal Analysis',
          description: "A desktop app to generate, record, filter and denoise signals, with live FFT and spectrogram views.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/2_real_time_signal_analysis/";
            },},{id: "projects-simplr",
          title: 'simplr',
          description: "A command-line tool that explains CMake build errors in plain English using a local LLM.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/2_simplr/";
            },},{id: "projects-nao-tutor-humanoid-teaching-assistant",
          title: 'NAO Tutor: Humanoid Teaching Assistant',
          description: "Ongoing research project. Details are private for now.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/3_nao_tutor/";
            },},{id: "projects-escape-from-phobos-space-autonomy-competition",
          title: 'Escape from Phobos: Space Autonomy Competition',
          description: "Guidance and control that flies a shuttle through a moving debris field with MPC and EKF tracking.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/4_escape_from_phobos/";
            },},{id: "projects-reaction-wheel-self-balancing-robot",
          title: 'Reaction-Wheel Self-Balancing Robot',
          description: "LQR with an adaptive balance point, validated in MuJoCo, with ESP32 firmware.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/5_lqr_reaction_wheel/";
            },},{id: "projects-gripx-mobile-manipulator-in-simulation",
          title: 'GripX: Mobile Manipulator in Simulation',
          description: "An Ackermann-steered base with an arm and parallel gripper, simulated in Gazebo with ros2_control.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/6_gripx/";
            },},{
        id: 'social-email',
        title: 'email',
        section: 'Socials',
        handler: () => {
          window.open("mailto:%66%61%69%7A%75%72%72%61%68%6D%61%6E.%66%61%79%65%7A@%67%6D%61%69%6C.%63%6F%6D", "_blank");
        },
      },{
        id: 'social-github',
        title: 'GitHub',
        section: 'Socials',
        handler: () => {
          window.open("https://github.com/attheratefayez", "_blank");
        },
      },{
        id: 'social-linkedin',
        title: 'LinkedIn',
        section: 'Socials',
        handler: () => {
          window.open("https://www.linkedin.com/in/attheratefayez", "_blank");
        },
      },{
      id: 'light-theme',
      title: 'Change theme to light',
      description: 'Change the theme of the site to Light',
      section: 'Theme',
      handler: () => {
        setThemeSetting("light");
      },
    },
    {
      id: 'dark-theme',
      title: 'Change theme to dark',
      description: 'Change the theme of the site to Dark',
      section: 'Theme',
      handler: () => {
        setThemeSetting("dark");
      },
    },
    {
      id: 'system-theme',
      title: 'Use system default theme',
      description: 'Change the theme of the site to System Default',
      section: 'Theme',
      handler: () => {
        setThemeSetting("system");
      },
    },];
