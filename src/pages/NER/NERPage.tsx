import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { User, MapPin, Building2, Calendar, Phone, Mail, CreditCard, Hash, Highlighter } from 'lucide-react';
import { mockNERResult } from '../../data/mockData';

const entityConfig = {
  PERSON: { icon: User, color: '#00E5FF', label: 'Persons' },
  LOCATION: { icon: MapPin, color: '#4CAF50', label: 'Locations' },
  ORGANIZATION: { icon: Building2, color: '#FFC107', label: 'Organizations' },
  DATE: { icon: Calendar, color: '#CE93D8', label: 'Dates' },
  PHONE: { icon: Phone, color: '#FF5252', label: 'Phone Numbers' },
  EMAIL: { icon: Mail, color: '#64B5F6', label: 'Email Addresses' },
  PASSPORT: { icon: CreditCard, color: '#FFB74D', label: 'Passport Numbers' },
};

const NERPage: React.FC = () => {
  const [selected, setSelected] = useState<string | null>(null);

  const entityTypes = [...new Set(mockNERResult.entities.map(e => e.type))];

  const grouped = entityTypes.reduce((acc, type) => {
    acc[type] = mockNERResult.entities.filter(e => e.type === type);
    return acc;
  }, {} as Record<string, typeof mockNERResult.entities>);

  const filteredEntities = selected
    ? mockNERResult.entities.filter(e => e.type === selected)
    : mockNERResult.entities;

  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      className="space-y-5"
    >
      <div>
        <h1 className="text-2xl font-display font-bold text-sentinel-text">NER Analysis</h1>
        <p className="text-sm text-sentinel-textMuted mt-0.5">
          Named Entity Recognition — Extracted intelligence entities
        </p>
      </div>

      {/* Entity type filter cards */}
      <div className="grid grid-cols-3 md:grid-cols-7 gap-2">
        {entityTypes.map(type => {
          const config = entityConfig[type as keyof typeof entityConfig];
          if (!config) return null;
          const count = grouped[type]?.length || 0;
          const isActive = selected === type;
          return (
            <motion.div
              key={type}
              whileHover={{ scale: 1.04, y: -2 }}
              whileTap={{ scale: 0.97 }}
              onClick={() => setSelected(isActive ? null : type)}
              className="glass-card p-3 text-center cursor-pointer transition-all duration-200"
              style={{
                borderColor: isActive ? `${config.color}50` : `${config.color}15`,
                background: isActive ? `${config.color}12` : undefined,
              }}
            >
              <config.icon size={20} style={{ color: config.color }} className="mx-auto mb-1.5" />
              <p className="text-xs font-bold" style={{ color: config.color }}>{count}</p>
              <p className="text-xs text-sentinel-textMuted" style={{ fontSize: 10 }}>{config.label}</p>
            </motion.div>
          );
        })}
        <motion.div
          whileHover={{ scale: 1.04, y: -2 }}
          onClick={() => setSelected(null)}
          className="glass-card p-3 text-center cursor-pointer"
          style={{ borderColor: selected === null ? 'rgba(0,229,255,0.4)' : undefined }}
        >
          <Hash size={20} className="text-sentinel-primary mx-auto mb-1.5" />
          <p className="text-xs font-bold text-sentinel-primary">{mockNERResult.entities.length}</p>
          <p className="text-xs text-sentinel-textMuted" style={{ fontSize: 10 }}>All</p>
        </motion.div>
      </div>

      {/* Main content */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-5">
        {/* Entity cards */}
        <div className="space-y-3">
          <h2 className="text-sm font-semibold text-sentinel-text">
            {selected ? `${entityConfig[selected as keyof typeof entityConfig]?.label || selected}` : 'All Entities'}
            <span className="text-sentinel-textMuted ml-2 text-xs">({filteredEntities.length})</span>
          </h2>
          {filteredEntities.map(entity => {
            const config = entityConfig[entity.type as keyof typeof entityConfig];
            if (!config) return null;
            return (
              <motion.div
                key={entity.id}
                initial={{ opacity: 0, x: -10 }}
                animate={{ opacity: 1, x: 0 }}
                whileHover={{ x: 4 }}
                className="glass-card p-4 flex items-center gap-3 cursor-pointer"
                style={{ borderColor: `${config.color}20` }}
              >
                <div className="w-10 h-10 rounded-xl flex items-center justify-center flex-shrink-0"
                  style={{ background: `${config.color}12`, border: `1px solid ${config.color}25` }}>
                  <config.icon size={18} style={{ color: config.color }} />
                </div>
                <div className="flex-1">
                  <p className="font-semibold text-sm text-sentinel-text">{entity.text}</p>
                  <div className="flex items-center gap-2 mt-0.5">
                    <span className="text-xs px-1.5 py-0.5 rounded"
                      style={{ background: `${config.color}15`, color: config.color, fontSize: 10, fontWeight: 700 }}>
                      {entity.type}
                    </span>
                    <span className="text-xs text-sentinel-textMuted font-mono">
                      {(entity.confidence * 100).toFixed(1)}% confidence
                    </span>
                  </div>
                </div>
                <div className="flex-shrink-0">
                  <div
                    className="w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold font-mono"
                    style={{
                      background: `conic-gradient(${config.color} ${entity.confidence * 360}deg, rgba(255,255,255,0.05) 0deg)`,
                      color: config.color,
                    }}
                  >
                  </div>
                </div>
              </motion.div>
            );
          })}
        </div>

        {/* Highlighted text panel */}
        <div className="glass-card p-5 space-y-4">
          <div className="flex items-center gap-2">
            <Highlighter size={16} className="text-sentinel-warning" />
            <h2 className="text-sm font-semibold text-sentinel-text">Entity Highlighting</h2>
          </div>

          <div
            className="rounded-xl p-4 text-sm leading-relaxed"
            style={{
              background: 'rgba(0,0,0,0.3)',
              border: '1px solid rgba(255,255,255,0.05)',
              minHeight: 200,
            }}
          >
            {/* Simulated highlighted text */}
            <p className="text-sentinel-textMuted mb-3 text-xs">Translation with highlighted entities:</p>
            <p style={{ lineHeight: 2.2 }}>
              <span style={{ background: 'rgba(0,229,255,0.2)', color: '#00E5FF', padding: '2px 6px', borderRadius: 4 }}>Rajesh Kumar Singh</span>
              {' '}from the{' '}
              <span style={{ background: 'rgba(255,193,7,0.2)', color: '#FFC107', padding: '2px 6px', borderRadius: 4 }}>Ministry of External Affairs</span>
              {' '}in{' '}
              <span style={{ background: 'rgba(76,175,80,0.2)', color: '#4CAF50', padding: '2px 6px', borderRadius: 4 }}>New Delhi</span>
              {' '}has been summoned for a meeting on{' '}
              <span style={{ background: 'rgba(206,147,216,0.2)', color: '#CE93D8', padding: '2px 6px', borderRadius: 4 }}>15 August 2026</span>
              {'. Contact: '}
              <span style={{ background: 'rgba(255,82,82,0.2)', color: '#FF5252', padding: '2px 6px', borderRadius: 4 }}>+91-9876543210</span>
              {'. Passport: '}
              <span style={{ background: 'rgba(255,183,77,0.2)', color: '#FFB74D', padding: '2px 6px', borderRadius: 4 }}>K9827364A</span>
              {'. Port Authority: '}
              <span style={{ background: 'rgba(255,193,7,0.2)', color: '#FFC107', padding: '2px 6px', borderRadius: 4 }}>Mumbai Port Authority</span>
            </p>
          </div>

          {/* Legend */}
          <div className="grid grid-cols-2 gap-2">
            {Object.entries(entityConfig).slice(0, 6).map(([type, config]) => (
              <div key={type} className="flex items-center gap-2">
                <div className="w-3 h-3 rounded" style={{ background: `${config.color}40`, border: `1px solid ${config.color}` }} />
                <span className="text-xs text-sentinel-textMuted">{type}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </motion.div>
  );
};

export default NERPage;
