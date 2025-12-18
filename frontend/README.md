# LearnOS AI - Frontend

Modern Next.js 14 frontend for adaptive learning platform.

## Features

- **Student Dashboard**: Learning path, tutor chat, analytics
- **Parent Dashboard**: Child progress monitoring
- **Teacher Co-Pilot**: Lesson planning, quiz generation
- **AI Tutor Chat**: RAG-powered intelligent tutoring
- **Offline Support**: IndexedDB for offline learning
- **Responsive Design**: Mobile-first with Tailwind CSS
- **Animations**: Smooth transitions with Framer Motion
- **Analytics**: Rich charts with Recharts

## Tech Stack

- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS + ShadCN UI
- **Animations**: Framer Motion
- **Charts**: Recharts
- **State**: Zustand
- **Offline**: Dexie (IndexedDB wrapper)
- **API**: Axios
- **Notifications**: React Hot Toast

## Project Structure

```
src/
  ├── app/
  │   ├── layout.tsx           # Root layout
  │   ├── page.tsx             # Landing page
  │   ├── auth/                # Auth pages
  │   ├── student/             # Student routes
  │   ├── parent/              # Parent routes
  │   └── teacher/             # Teacher routes
  ├── components/
  │   ├── ui/                  # ShadCN components
  │   ├── auth/                # Auth components
  │   ├── student/             # Student components
  │   ├── parent/              # Parent components
  │   ├── teacher/             # Teacher components
  │   ├── chat/                # Chat components
  │   └── common/              # Shared components
  ├── hooks/                   # Custom hooks
  ├── lib/                     # Utilities
  ├── stores/                  # Zustand stores
  ├── types/                   # TypeScript types
  └── styles/                  # Global styles
```

## Setup

```bash
# Install dependencies
npm install

# Create .env.local
cp .env.example .env.local

# Run dev server
npm run dev

# Build for production
npm build
npm start
```

## Environment Variables

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_NAME=LearnOS AI
```

## Development

- `npm run dev` - Start dev server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint
- `npm run type-check` - Check types

## Key Features Implementation

### Authentication
- Login/register with role selection
- JWT token management
- Protected routes with middleware
- Persistent auth state

### Student Learning
- Adaptive lesson recommendations
- Interactive tutor chat with RAG
- Performance analytics
- Learning path visualization
- Offline sync support

### Parent Monitoring
- Child progress tracking
- Performance alerts
- Learning insights
- Engagement metrics

### Teacher Tools
- AI lesson plan generator
- Smart quiz creator
- Class analytics
- Student performance tracking

### Offline Support
- IndexedDB storage
- Auto-sync when online
- Conflict resolution
- Status indicators

## API Integration

All pages are wired to the backend APIs at `NEXT_PUBLIC_API_URL`. See `src/lib/api.ts` for the API client.

## Components

### ShadCN UI Components
- Button, Card, Dialog, Input, Select
- Dropdown Menu, Alert Dialog
- Tabs, Progress, Toast
- And more...

### Custom Components
- TutorChat: AI tutor interface
- LearningPath: Lesson progression
- StudentDashboard: Main student hub
- TeacherCoPilot: Teacher interface
- ParentDashboard: Parent monitoring

## Authentication Flow

1. User visits landing page
2. Clicks "Get Started"
3. Selects role (student/teacher/parent)
4. Registers or logs in
5. JWT token stored in localStorage
6. Redirected to dashboard
7. Protected routes enforced by middleware

## Offline Support

- IndexedDB stores:
  - `tutor_messages`: Chat history
  - `attempts`: Quiz responses
  - `sync_queue`: Pending syncs
  - `settings`: Local preferences
- Auto-sync when connection restored
- Offline indicator in UI
- Queue management and conflict resolution

## Performance

- Code splitting via Next.js dynamic imports
- Optimized images with next/image
- CSS-in-JS with Tailwind
- Lazy loading for modals and components
- Memoization of expensive computations

## Security

- JWT token in localStorage (consider secure cookie for production)
- Input validation on client
- CORS handled by backend
- No sensitive data in URL params
- Secure auth middleware

## Browser Support

- Chrome/Edge (latest 2 versions)
- Firefox (latest 2 versions)
- Safari (latest 2 versions)
- Mobile browsers (iOS Safari, Chrome Android)

## Contributing

1. Follow TypeScript strict mode
2. Use functional components with hooks
3. Keep components small and focused
4. Add proper TypeScript types
5. Write clear commit messages

## License

MIT
