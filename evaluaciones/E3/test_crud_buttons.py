"""
Test para verificar que los botones CRUD de todas las entidades funcionan.
Prueba: Crear, Leer, Actualizar y Eliminar registros.
"""
import unittest
import sys
from typing import Dict, Any, List
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

# Importar configuración y servicios
from config import DB_CONFIG, API_CONFIG
from database import (
    EmployeeCRUD, ProjectCRUD, DepartmentCRUD, IndicatorCRUD
)
from backend.services.auth_service import AuthService
from backend.services.employee_service import EmployeeService
from backend.services.project_service import ProjectService
from backend.services.department_service import DepartmentService
from backend.services.indicator_service import IndicatorService
from backend.common.api_connector import APIConnector
from backend.parsers.indicator_parser import MindicadorParser


class TestCRUDOperations(unittest.TestCase):
    """Test CRUD operations para todas las entidades."""

    @classmethod
    def setUpClass(cls):
        """Inicializar servicios una sola vez."""
        logger.info("=" * 60)
        logger.info("INICIANDO TESTS CRUD")
        logger.info("=" * 60)
        
        cls.employee_crud = EmployeeCRUD()
        cls.project_crud = ProjectCRUD()
        cls.department_crud = DepartmentCRUD()
        cls.indicator_crud = IndicatorCRUD()
        
        cls.auth_service = AuthService(cls.employee_crud)
        cls.employee_service = EmployeeService(cls.employee_crud, cls.project_crud, cls.department_crud)
        cls.project_service = ProjectService(cls.project_crud, cls.employee_crud)
        cls.department_service = DepartmentService(cls.department_crud, cls.employee_crud)
        
        # Inicializar parser e indicator service
        cls.parser = MindicadorParser()
        cls.indicator_service = IndicatorService(API_CONFIG, cls.parser, cls.indicator_crud)

    def setUp(self):
        """Preparación antes de cada test."""
        pass

    # ============================================================
    # TESTS DE DEPARTMENTS (DEPARTAMENTOS)
    # ============================================================

    def test_01_create_department(self):
        """CREATE - Crear un nuevo departamento."""
        logger.info("\n▶ TEST: Crear Departamento")
        
        result = self.department_crud.create("Departamento Test")
        self.assertTrue(result, "No se pudo crear el departamento")
        
        # Verificar que existe
        depts = self.department_crud.get_all()
        test_dept = [d for d in depts if d['name'] == "Departamento Test"]
        self.assertGreater(len(test_dept), 0, "Departamento no encontrado")
        
        logger.info("✓ Departamento creado correctamente")
        self.dept_id = test_dept[0]['department_id']

    def test_02_read_all_departments(self):
        """READ - Leer todos los departamentos."""
        logger.info("\n▶ TEST: Leer Todos los Departamentos")
        
        depts = self.department_crud.get_all()
        self.assertIsInstance(depts, list, "get_all debe retornar una lista")
        self.assertGreater(len(depts), 0, "Debe haber al menos un departamento")
        
        logger.info(f"✓ Se encontraron {len(depts)} departamentos")
        for dept in depts:
            logger.info(f"  - {dept['name']}")

    def test_03_read_department_by_id(self):
        """READ - Leer un departamento específico."""
        logger.info("\n▶ TEST: Leer Departamento por ID")
        
        depts = self.department_crud.get_all()
        self.assertGreater(len(depts), 0)
        
        dept_id = depts[0]['department_id']
        dept = self.department_crud.get_by_id(dept_id)
        
        self.assertIsNotNone(dept, "No se encontró el departamento")
        self.assertEqual(dept['department_id'], dept_id)
        
        logger.info(f"✓ Departamento encontrado: {dept['name']}")

    def test_04_update_department(self):
        """UPDATE - Actualizar un departamento."""
        logger.info("\n▶ TEST: Actualizar Departamento")
        
        depts = self.department_crud.get_all()
        dept = [d for d in depts if d['name'] == "Departamento Test"]
        self.assertGreater(len(dept), 0)
        
        dept_id = dept[0]['department_id']
        result = self.department_crud.update(dept_id, name="Departamento Test Actualizado")
        
        self.assertTrue(result, "No se pudo actualizar el departamento")
        
        # Verificar que se actualizó
        updated_dept = self.department_crud.get_by_id(dept_id)
        self.assertEqual(updated_dept['name'], "Departamento Test Actualizado")
        
        logger.info(f"✓ Departamento actualizado: {updated_dept['name']}")

    # ============================================================
    # TESTS DE EMPLOYEES (EMPLEADOS)
    # ============================================================

    def test_05_create_employee(self):
        """CREATE - Crear un nuevo empleado."""
        logger.info("\n▶ TEST: Crear Empleado")
        
        result = self.auth_service.register(
            username="test_employee",
            password="TestPass123!",
            department_id=None
        )
        
        self.assertTrue(result[0], f"No se pudo crear empleado: {result[1]}")
        
        logger.info("✓ Empleado creado correctamente")

    def test_06_read_all_employees(self):
        """READ - Leer todos los empleados."""
        logger.info("\n▶ TEST: Leer Todos los Empleados")
        
        employees = self.employee_crud.get_all()
        self.assertIsInstance(employees, list)
        self.assertGreater(len(employees), 0, "Debe haber al menos un empleado")
        
        logger.info(f"✓ Se encontraron {len(employees)} empleados")
        for emp in employees:
            logger.info(f"  - {emp['username']} (rol: {emp['rol']})")

    def test_07_read_employee_by_id(self):
        """READ - Leer un empleado específico."""
        logger.info("\n▶ TEST: Leer Empleado por ID")
        
        employees = self.employee_crud.get_all()
        self.assertGreater(len(employees), 0)
        
        emp_id = employees[0]['employee_id']
        emp = self.employee_crud.get_by_id(emp_id)
        
        self.assertIsNotNone(emp)
        self.assertEqual(emp['employee_id'], emp_id)
        
        logger.info(f"✓ Empleado encontrado: {emp['username']}")

    def test_08_update_employee(self):
        """UPDATE - Actualizar un empleado."""
        logger.info("\n▶ TEST: Actualizar Empleado")
        
        employees = self.employee_crud.get_all()
        emp = [e for e in employees if e['username'] == 'test_employee']
        self.assertGreater(len(emp), 0, "Empleado de prueba no encontrado")
        
        emp_id = emp[0]['employee_id']
        result = self.employee_crud.update(emp_id, rol='manager')
        
        self.assertTrue(result, "No se pudo actualizar el empleado")
        
        # Verificar
        updated_emp = self.employee_crud.get_by_id(emp_id)
        self.assertEqual(updated_emp['rol'], 'manager')
        
        logger.info(f"✓ Empleado actualizado: {updated_emp['username']} (rol: {updated_emp['rol']})")

    def test_09_authenticate_employee(self):
        """AUTH - Autenticar un empleado."""
        logger.info("\n▶ TEST: Autenticar Empleado")
        
        result = self.auth_service.authenticate("test_employee", "TestPass123!")
        self.assertIsNotNone(result, "No se pudo autenticar")
        
        logger.info("✓ Empleado autenticado correctamente")

    # ============================================================
    # TESTS DE PROJECTS (PROYECTOS)
    # ============================================================

    def test_10_create_project(self):
        """CREATE - Crear un nuevo proyecto."""
        logger.info("\n▶ TEST: Crear Proyecto")
        
        employees = self.employee_crud.get_all()
        self.assertGreater(len(employees), 0)
        
        emp_id = employees[0]['employee_id']
        result = self.project_crud.create(
            title="Proyecto Test",
            description="Descripción del proyecto de prueba",
            employee_id=emp_id,
            due_date="2025-12-31"
        )
        
        self.assertTrue(result, "No se pudo crear el proyecto")
        
        logger.info("✓ Proyecto creado correctamente")

    def test_11_read_all_projects(self):
        """READ - Leer todos los proyectos."""
        logger.info("\n▶ TEST: Leer Todos los Proyectos")
        
        projects = self.project_crud.get_all()
        self.assertIsInstance(projects, list)
        self.assertGreater(len(projects), 0, "Debe haber al menos un proyecto")
        
        logger.info(f"✓ Se encontraron {len(projects)} proyectos")
        for proj in projects:
            logger.info(f"  - {proj['title']} (estado: {proj['estado']})")

    def test_12_read_project_by_id(self):
        """READ - Leer un proyecto específico."""
        logger.info("\n▶ TEST: Leer Proyecto por ID")
        
        projects = self.project_crud.get_all()
        self.assertGreater(len(projects), 0)
        
        proj_id = projects[0]['project_id']
        proj = self.project_crud.get_by_id(proj_id)
        
        self.assertIsNotNone(proj)
        self.assertEqual(proj['project_id'], proj_id)
        
        logger.info(f"✓ Proyecto encontrado: {proj['title']}")

    def test_13_update_project(self):
        """UPDATE - Actualizar un proyecto."""
        logger.info("\n▶ TEST: Actualizar Proyecto")
        
        projects = self.project_crud.get_all()
        proj = [p for p in projects if p['title'] == 'Proyecto Test']
        self.assertGreater(len(proj), 0)
        
        proj_id = proj[0]['project_id']
        result = self.project_crud.update(
            proj_id,
            title="Proyecto Test Actualizado",
            estado="IN_PROGRESS"
        )
        
        self.assertTrue(result, "No se pudo actualizar el proyecto")
        
        # Verificar
        updated_proj = self.project_crud.get_by_id(proj_id)
        self.assertEqual(updated_proj['title'], "Proyecto Test Actualizado")
        self.assertEqual(updated_proj['estado'], "IN_PROGRESS")
        
        logger.info(f"✓ Proyecto actualizado: {updated_proj['title']} (estado: {updated_proj['estado']})")

    # ============================================================
    # TESTS DE INDICATORS (INDICADORES)
    # ============================================================

    def test_14_create_indicator(self):
        """CREATE - Guardar un indicador económico."""
        logger.info("\n▶ TEST: Guardar Indicador")
        
        employees = self.employee_crud.get_all()
        emp_id = employees[0]['employee_id']
        
        result = self.indicator_crud.create(
            nombre_indicador="UF",
            fecha_valor="2025-11-16",
            monto_valor=36850.50,
            usuario_id=emp_id,
            sitio_proveedor="mindicador.cl"
        )
        
        self.assertTrue(result, "No se pudo guardar el indicador")
        
        logger.info("✓ Indicador guardado correctamente")

    def test_15_read_all_indicators(self):
        """READ - Leer todos los indicadores."""
        logger.info("\n▶ TEST: Leer Todos los Indicadores")
        
        indicators = self.indicator_crud.get_all()
        self.assertIsInstance(indicators, list)
        self.assertGreater(len(indicators), 0, "Debe haber al menos un indicador")
        
        logger.info(f"✓ Se encontraron {len(indicators)} indicadores")
        for ind in indicators:
            logger.info(f"  - {ind['nombre_indicador']}: {ind['monto_valor']}")

    def test_16_read_indicator_by_id(self):
        """READ - Leer un indicador específico."""
        logger.info("\n▶ TEST: Leer Indicador por ID")
        
        indicators = self.indicator_crud.get_all()
        self.assertGreater(len(indicators), 0)
        
        ind_id = indicators[0]['indicator_id']
        ind = self.indicator_crud.get_by_id(ind_id)
        
        self.assertIsNotNone(ind)
        self.assertEqual(ind['indicator_id'], ind_id)
        
        logger.info(f"✓ Indicador encontrado: {ind['nombre_indicador']}")

    # ============================================================
    # TESTS DE ELIMINACIÓN
    # ============================================================

    def test_17_delete_indicator(self):
        """DELETE - Eliminar un indicador."""
        logger.info("\n▶ TEST: Eliminar Indicador")
        
        indicators = self.indicator_crud.get_all()
        self.assertGreater(len(indicators), 0)
        
        ind_id = indicators[0]['indicator_id']
        result = self.indicator_crud.delete(ind_id)
        
        self.assertTrue(result, "No se pudo eliminar el indicador")
        
        # Verificar que fue eliminado
        deleted_ind = self.indicator_crud.get_by_id(ind_id)
        self.assertIsNone(deleted_ind)
        
        logger.info("✓ Indicador eliminado correctamente")

    def test_18_delete_project(self):
        """DELETE - Eliminar un proyecto."""
        logger.info("\n▶ TEST: Eliminar Proyecto")
        
        projects = self.project_crud.get_all()
        proj = [p for p in projects if p['title'] == 'Proyecto Test Actualizado']
        self.assertGreater(len(proj), 0)
        
        proj_id = proj[0]['project_id']
        result = self.project_crud.delete(proj_id)
        
        self.assertTrue(result, "No se pudo eliminar el proyecto")
        
        # Verificar
        deleted_proj = self.project_crud.get_by_id(proj_id)
        self.assertIsNone(deleted_proj)
        
        logger.info("✓ Proyecto eliminado correctamente")

    def test_19_delete_employee(self):
        """DELETE - Eliminar un empleado."""
        logger.info("\n▶ TEST: Eliminar Empleado")
        
        employees = self.employee_crud.get_all()
        emp = [e for e in employees if e['username'] == 'test_employee']
        self.assertGreater(len(emp), 0)
        
        emp_id = emp[0]['employee_id']
        result = self.employee_crud.delete(emp_id)
        
        self.assertTrue(result, "No se pudo eliminar el empleado")
        
        # Verificar
        deleted_emp = self.employee_crud.get_by_id(emp_id)
        self.assertIsNone(deleted_emp)
        
        logger.info("✓ Empleado eliminado correctamente")

    def test_20_delete_department(self):
        """DELETE - Eliminar un departamento sin empleados asignados."""
        logger.info("\n▶ TEST: Eliminar Departamento")
        
        depts = self.department_crud.get_all()
        dept = [d for d in depts if d['name'] == 'Departamento Test Actualizado']
        
        if len(dept) > 0:
            dept_id = dept[0]['department_id']
            result = self.department_crud.delete(dept_id)
            
            self.assertTrue(result, "No se pudo eliminar el departamento")
            
            # Verificar
            deleted_dept = self.department_crud.get_by_id(dept_id)
            self.assertIsNone(deleted_dept)
            
            logger.info("✓ Departamento eliminado correctamente")
        else:
            logger.info("⊘ Departamento no encontrado (puede haber sido eliminado)")

    # ============================================================
    # TESTS DE SERVICIO (CAPAS SUPERIORES)
    # ============================================================

    def test_21_employee_service_get_all_with_departments(self):
        """SERVICE - Obtener empleados con información de departamentos."""
        logger.info("\n▶ TEST: Servicio - Obtener Empleados con Departamentos")
        
        employees = self.employee_service.get_all_employees()
        self.assertIsInstance(employees, list)
        self.assertGreater(len(employees), 0)
        
        logger.info(f"✓ Se obtuvieron {len(employees)} empleados con departamentos")
        for emp in employees[:3]:  # Mostrar los primeros 3
            logger.info(f"  - {emp.get('username')} (depto: {emp.get('department')})")

    def test_22_project_service_get_employee_projects(self):
        """SERVICE - Obtener proyectos de un empleado."""
        logger.info("\n▶ TEST: Servicio - Obtener Proyectos del Empleado")
        
        employees = self.employee_crud.get_all()
        if len(employees) > 0:
            emp_id = employees[0]['employee_id']
            projects = self.project_service.get_projects_by_employee(emp_id)
            
            self.assertIsInstance(projects, list)
            logger.info(f"✓ Se obtuvieron {len(projects)} proyectos para el empleado")
        else:
            logger.info("⊘ No hay empleados para probar")


def run_tests():
    """Ejecutar todos los tests."""
    logger.info("\n" + "=" * 60)
    logger.info("SUITE DE TESTS CRUD - TODAS LAS ENTIDADES")
    logger.info("=" * 60 + "\n")
    
    # Crear suite de tests
    suite = unittest.TestLoader().loadTestsFromTestCase(TestCRUDOperations)
    
    # Ejecutar con verbosidad
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Resumen final
    logger.info("\n" + "=" * 60)
    logger.info("RESUMEN DE TESTS")
    logger.info("=" * 60)
    logger.info(f"Tests ejecutados: {result.testsRun}")
    logger.info(f"✓ Exitosos: {result.testsRun - len(result.failures) - len(result.errors)}")
    logger.info(f"✗ Fallos: {len(result.failures)}")
    logger.info(f"✗ Errores: {len(result.errors)}")
    logger.info("=" * 60 + "\n")
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
