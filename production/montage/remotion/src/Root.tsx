import React from 'react';
import {Composition} from 'remotion';
import {WeeklyReport} from './WeeklyReport';
export const RemotionRoot: React.FC = () => (
  <Composition id="WeeklyReport" component={WeeklyReport} durationInFrames={300} fps={30} width={1080} height={1920}/>
);
