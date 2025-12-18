# Frontend Setup Guide

## Quick Start

### Prerequisites
- Node.js 18+ and npm/yarn
- Backend running on `http://localhost:8000`

### Installation

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Copy environment variables
cp .env.example .env.local

# Start development server
npm run dev
```

The app will be available at `http://localhost:3000`

## Environment Setup

Create `.env.local`:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_NAME=LearnOS AI
NEXT_PUBLIC_ENABLE_OFFLINE=true
```

## Project Structure

### Key Directories
```
src/
├── app/                    # Next.js pages (App Router)
│   ├── auth/              # Authentication pages
│   ├── student/           # Student dashboard & features
│   ├── teacher/           # Teacher Co-Pilot
│   └── parent/            # Parent monitoring
├── components/            # React components
│   ├── ui/               # ShadCN components
│   ├── auth/             # Auth components
│   ├── student/          # Student components
│   ├── teacher/          # Teacher components
│   └── common/           # Shared components
├── hooks/                 # Custom hooks
│   ├── useAuth.ts        # Auth management
│   ├── useOfflineSync.ts # Offline support
│   └── useApi.ts         # API calls
├── lib/                   # Utilities
│   ├── api.ts            # API client
│   ├── db.ts             # Dexie/IndexedDB
│   └── utils.ts          # Helper functions
├── stores/                # Zustand stores
│   └── auth.ts           # Auth state
└── types/                 # TypeScript types
```

## Key Features

### Authentication
- Email/password login and registration
- Role-based routing (student/teacher/parent)
- JWT token management in localStorage
- Protected routes via middleware

### Student Features
- Dashboard with analytics
- AI tutor chat with RAG integration
- Lesson browser and viewer
- Progress tracking
- Offline support

### Teacher Features
- Lesson plan generator
- Quiz generator with Bloom levels
- Class analytics
- Student performance tracking

### Parent Features
- Child progress monitoring
- Performance alerts
- Engagement metrics
- Learning insights

### Offline Support
- IndexedDB for local storage
- Auto-sync when online
- Message queuing
- Status indicators

## API Integration

All pages connect to backend at `NEXT_PUBLIC_API_URL`. The API client is in `src/lib/api.ts`.

### Example API Call
```typescript
import { apiClient } from '@/lib/api'

// Get student profile
const profile = await apiClient.getStudentProfile()

// Send tutor message
const response = await apiClient.sendTutorMessage('What is algebra?')

// Get analytics
const analytics = await apiClient.getAnalyticsSummary()
```

## Component Architecture

### ShadCN Components Used
- Button, Input, Select, Textarea
- Card, CardHeader, CardContent, CardTitle
- Tabs, TabsList, TabsTrigger, TabsContent
- Progress, Dialog, AlertDialog
- DropdownMenu, Toast

### Custom Components
- TutorChat: AI tutor interface
- LearningPath: Lesson progression
- StudentDashboard: Main hub
- TeacherCoPilot: Teacher interface
- ParentDashboard: Parent monitoring

## State Management

### Zustand Stores
- `useAuthStore`: User and auth state
- Persisted to localStorage

### React Query (Optional)
Could be added for advanced caching:
```bash
npm install @tanstack/react-query
```

## Styling

### Tailwind CSS
- Configured with custom colors
- Dark mode support
- Responsive design patterns

### CSS Variables
Colors defined in `globals.css`:
- `--primary`: Main brand color
- `--secondary`: Secondary color
- `--accent`: Highlight color
- `--destructive`: Error/danger color

## Animations

### Framer Motion
Used for:
- Page transitions
- Component entrance animations
- Hover effects
- Loading states

Example:
```typescript
<motion.div
  initial={{ opacity: 0, y: 20 }}
  animate={{ opacity: 1, y: 0 }}
  exit={{ opacity: 0, y: -20 }}
>
  Content
</motion.div>
```

## Database (IndexedDB)

### Dexie Setup
```typescript
import { db } from '@/lib/db'

// Save tutor message
await db.saveTutorMessage({
  messageId: 'msg-1',
  role: 'user',
  content: 'Hello',
  timestamp: Date.now(),
  synced: false,
})

// Get messages
const messages = await db.getTutorMessages(50)
```

## Testing

### Unit Tests (Optional)
```bash
npm install --save-dev jest @testing-library/react
npm test
```

### E2E Tests (Optional)
```bash
npm install --save-dev cypress
npx cypress open
```

## Development Commands

```bash
# Start dev server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Run linting
npm run lint

# Type check
npm run type-check
```

## Deployment

### Vercel (Recommended)
```bash
npm install -g vercel
vercel
```

### Docker
```bash
docker build -t learnos-frontend .
docker run -p 3000:3000 learnos-frontend
```

### Environment Variables (Production)
Set in your deployment platform:
- `NEXT_PUBLIC_API_URL`: Backend URL
- `NEXT_PUBLIC_APP_NAME`: App name
- `NEXT_PUBLIC_ENABLE_OFFLINE`: Offline support toggle

## Browser Support

- Chrome/Edge (latest 2 versions)
- Firefox (latest 2 versions)
- Safari (latest 2 versions)
- Mobile browsers (iOS Safari, Chrome Android)

## Performance Optimization

### Code Splitting
- Automatic via Next.js
- Dynamic imports for heavy components

### Image Optimization
- Use `next/image` for images
- Automatic lazy loading

### CSS Optimization
- Tailwind CSS purges unused styles
- CSS-in-JS eliminated

## Security Considerations

1. **JWT Storage**
   - Currently in localStorage
   - For production, consider httpOnly cookies

2. **API Security**
   - Backend handles CORS
   - API key management via environment variables
   - Request validation

3. **Data Validation**
   - Client-side with Pydantic schemas
   - Backend validation required

## Troubleshooting

### API Connection Issues
- Verify `NEXT_PUBLIC_API_URL` is correct
- Check backend is running
- Check CORS settings in backend

### Offline Mode Not Working
- Check browser supports IndexedDB
- Verify offline hooks are used
- Check browser's app storage quota

### Authentication Issues
- Clear localStorage: `localStorage.clear()`
- Ensure token is valid
- Check JWT expiration

### UI Issues
- Clear browser cache
- Check Tailwind CSS build
- Verify color configuration

## Contributing

1. Follow TypeScript strict mode
2. Use functional components with hooks
3. Keep components focused and small
4. Add proper type annotations
5. Write clear commit messages

## Resources

- [Next.js Documentation](https://nextjs.org/docs)
- [Tailwind CSS](https://tailwindcss.com)
- [Framer Motion](https://www.framer.com/motion)
- [Recharts](https://recharts.org)
- [Dexie](https://dexie.org)
- [Zustand](https://github.com/pmndrs/zustand)
