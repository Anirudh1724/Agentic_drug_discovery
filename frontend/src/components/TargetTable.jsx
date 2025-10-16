import React, { useState, useMemo } from 'react';
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table";
import { ArrowUpDown } from 'lucide-react';

const TargetTable = ({ targets }) => {
  const [sortConfig, setSortConfig] = useState({ key: 'FinalScore', direction: 'descending' });

  const sortedItems = useMemo(() => {
    if (!targets) return [];
    let sortableItems = [...targets];
    if (sortConfig !== null) {
      sortableItems.sort((a, b) => {
        if (a[sortConfig.key] < b[sortConfig.key]) {
          return sortConfig.direction === 'ascending' ? -1 : 1;
        }
        if (a[sortConfig.key] > b[sortConfig.key]) {
          return sortConfig.direction === 'ascending' ? 1 : -1;
        }
        return 0;
      });
    }
    return sortableItems;
  }, [targets, sortConfig]);

  const requestSort = (key) => {
    let direction = 'ascending';
    if (sortConfig.key === key && sortConfig.direction === 'ascending') {
      direction = 'descending';
    }
    setSortConfig({ key, direction });
  };

  const SortableHeader = ({ columnKey, children }) => (
    <TableHead onClick={() => requestSort(columnKey)} className="cursor-pointer hover:bg-muted">
      <div className="flex items-center">
        {children}
        <ArrowUpDown className="ml-2 h-4 w-4" />
      </div>
    </TableHead>
  );

  return (
    <div className="rounded-2xl border bg-card text-card-foreground shadow-sm">
      <Table>
        <TableHeader>
          <TableRow>
            <SortableHeader columnKey="FinalScore">Final Score</SortableHeader>
            <SortableHeader columnKey="ConsensusScore">Consensus Score</SortableHeader>
            <SortableHeader columnKey="Confidence">Confidence</SortableHeader>
            <SortableHeader columnKey="Mentions">Mentions</SortableHeader>
            <TableHead>Validation Status</TableHead>
          </TableRow>
        </TableHeader>
        <TableBody>
          {sortedItems.map((item, index) => (
            <TableRow key={index}>
              <TableCell>{item.FinalScore.toFixed(4)}</TableCell>
              <TableCell>{item.ConsensusScore.toFixed(4)}</TableCell>
              <TableCell>{item.Confidence.toFixed(4)}</TableCell>
              <TableCell>{item.Mentions}</TableCell>
              <TableCell>
                <span className={`px-2 py-1 rounded-full text-xs font-medium ${item.validation_status === 'Validated' ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'}`}>
                  {item.validation_status}
                </span>
              </TableCell>
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </div>
  );
};

export default TargetTable;