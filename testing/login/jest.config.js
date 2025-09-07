const nextJest = require('next/jest')

const createJestConfig = nextJest({
  // Path to your Next.js app to load next.config.js and .env files
  dir: '../../client/',
})

// Add any custom config to be passed to Jest
const customJestConfig = {
  setupFilesAfterEnv: ['<rootDir>/jest.setup.js'],
  moduleNameMapping: {
    // Handle module aliases (this will be automatically configured for you based on your tsconfig.json paths)
    '^@/(.*)$': '<rootDir>/../../client/$1',
  },
  testEnvironment: 'jsdom',
  collectCoverageFrom: [
    '../../client/**/*.{js,jsx,ts,tsx}',
    '!../../client/**/*.d.ts',
    '!../../client/.next/**',
    '!../../client/out/**',
    '!../../client/coverage/**',
    '!../../client/node_modules/**',
  ],
  testMatch: [
    '<rootDir>/**/*.test.{js,jsx,ts,tsx}',
  ],
  transform: {
    '^.+\\.(js|jsx|ts|tsx)$': ['babel-jest', { presets: ['next/babel'] }],
  },
  transformIgnorePatterns: [
    '/node_modules/',
    '^.+\\.module\\.(css|sass|scss)$',
  ],
  moduleDirectories: ['node_modules', '<rootDir>/../../client'],
  testPathIgnorePatterns: [
    '<rootDir>/../../client/.next/',
    '<rootDir>/../../client/out/',
  ],
}

// createJestConfig is exported this way to ensure that next/jest can load the Next.js config which is async
module.exports = createJestConfig(customJestConfig)