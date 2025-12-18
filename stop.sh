#!/bin/bash
# LearnOS AI - Stop Script for Linux/Mac

echo "========================================"
echo " LearnOS AI - Stopping Platform..."
echo "========================================"
echo ""

docker-compose down

echo ""
echo "All services stopped."
echo ""
echo "To remove all data (fresh start):"
echo "  docker-compose down -v"
echo ""
