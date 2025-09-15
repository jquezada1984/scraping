#!/bin/bash

# Script para construir y ejecutar la aplicación en Docker

echo "🐳 Construyendo imagen Docker..."
docker-compose build

echo "🚀 Iniciando servicios..."
docker-compose up -d

echo "⏳ Esperando que los servicios estén listos..."
sleep 10

echo "📊 Estado de los servicios:"
docker-compose ps

echo ""
echo "✅ Aplicación disponible en:"
echo "   🌐 Web: http://localhost:5000"
echo "   🐰 RabbitMQ Management: http://localhost:15672 (admin/admin123)"
echo ""
echo "📝 Para ver logs:"
echo "   docker-compose logs -f web"
echo ""
echo "🛑 Para detener:"
echo "   docker-compose down"
