import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import assert from 'node:assert/strict';

const component = readFileSync(new URL('../src/components/PortfolioCommandCenter.tsx', import.meta.url), 'utf8');
const service = readFileSync(new URL('../src/services/portfolioDataService.ts', import.meta.url), 'utf8');
const entry = component.slice(component.indexOf('export default function PortfolioCommandCenter()'), component.indexOf('function LegacyDemoOverview()'));
const demo = service.slice(service.indexOf('async getDemoSnapshots()'), service.indexOf('async getAllCompanySnapshots()'));

test('production entry fails closed and demo requires explicit development opt-in', () => {
  assert.match(entry, /useState\(false\)/);
  assert.match(entry, /if \(import\.meta\.env\.DEV && showDemo\) \{\s*return <LegacyDemoOverview \/>/);
  assert.match(entry, /Verified performance data unavailable/);
  assert.match(entry, /Unavailable does not mean zero/);
  assert.doesNotMatch(entry, /portfolioDataService|OverviewView|CompanyCard|useEffect/);
});
test('legacy demo does not use configured database snapshot path', () => {
  assert.match(component, /portfolioDataService\.getDemoSnapshots\(\)/);
  assert.doesNotMatch(component, /getAllCompanySnapshots\(|setDataSource\(|VITE_AIM_SUPABASE/);
  assert.match(component, /Synthetic demonstration only/);
  assert.match(demo, /getAIMEnhancedMockSnapshot/);
  assert.doesNotMatch(demo, /getAIMSnapshot\(|getCompanySnapshot\(|supabase|fetch\(/i);
});
