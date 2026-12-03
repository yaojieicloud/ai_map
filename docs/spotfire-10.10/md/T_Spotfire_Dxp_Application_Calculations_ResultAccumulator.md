# ResultAccumulator Class

| ResultAccumulator Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Accumulator used to add the results of a calculation.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.CalculationsResultAccumulatorNamespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class ResultAccumulator : IDisposable
```

The ResultAccumulator type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddColumns(CalculationResultsIdentifier, DataTable, ColumnBuilder)](M_Spotfire_Dxp_Application_Calculations_ResultAccumulator_AddColumns.md) | Adds a column to an existing table or replaces it if it already exist. |
|   | [AddColumns(CalculationResultsIdentifier, DataTable, IEnumerableColumnBuilder)](M_Spotfire_Dxp_Application_Calculations_ResultAccumulator_AddColumns_1.md) | Adds columns to an existing table or replaces them if they already exist. |
|   | [AddTable(CalculationResultsIdentifier, String, ColumnBuilder)](M_Spotfire_Dxp_Application_Calculations_ResultAccumulator_AddTable.md) | Adds a completely new DataTable consisting of the columns provided here or replaces them if the table already exists. |
|   | [AddTable(CalculationResultsIdentifier, String, IEnumerableColumnBuilder)](M_Spotfire_Dxp_Application_Calculations_ResultAccumulator_AddTable_1.md) | Adds a completely new DataTable consisting of the columns provided here or replaces them if the table already exists. |
|   | [Dispose](M_Spotfire_Dxp_Application_Calculations_ResultAccumulator_Dispose.md) | Disposes this ResultAccumulator |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Examples

---

```csharp
protected override void CalculateCore(ResultAccumulator resultAccumulator) { //Get one or more column builders. ColumnBuilder<double> builder = GetColumnBuilder<double>(col.Name); // Perform the calculation and add items to the builder. ... builder.AddItem(2.0) ... // Naming combined with updates, deletions and uniqueness can be a surprisingly tricky thing. // This is one relatively hasslefree way of dealing with naming where the user doesn't get to name the table but // possibly the calculation itself. We let the framework take care of making names unique. // Then the user can only rename the table through the normal rename table interface in Data Table Properties. Alternatively it can // be renamed explicitly by the user in the update step. If the UI wants to pre-check // uniqueness remember the update scenario so you don't include the tablename you are about to update in the taken names. string targetTableName = null; if (CalculationResults.MyNewTable == null) { targetTableName = CalculationSettings.GetAncestor<Calculation>().Name; } else { targetTableName = CalculationResults.MyNewTable.Name; } //add a completely new table resultAccumulator.AddTable(MyCalculationResults.CalculationResultsIdentifiers.MyNewTable, targetTableName, myColumnBuilders); //and add some columns to an existing table resultAccumulator.AddColumns(MyCalculationResults.CalculationResultsIdentifiers.MyColumn, CalculationSettings.TableToPutResultIn, builder); }
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)