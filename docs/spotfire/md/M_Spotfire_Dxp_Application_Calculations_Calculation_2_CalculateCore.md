# CalculationTSettings, TResultsCalculateCore Method

| CalculationTSettings, TResultsCalculateCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Implement this method to perform the actual calculation.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected abstract void CalculateCore( ResultAccumulator resultAccumulator )
```

##### Parameters
resultAccumulatorType:[Spotfire.Dxp.Application.CalculationsResultAccumulator](T_Spotfire_Dxp_Application_Calculations_ResultAccumulator.md)The container to add resultcolumns etc. to
## Remarks

---
Note that no tables or columns are created until this method is finished. TheresultAccumulatoris just

            a temporary container so you cannot add for example columns to it and then try to find the instances of them in the[DataManager](T_Spotfire_Dxp_Data_DataManager.md)within the same pass of this method
## Examples

---

```csharp
protected override void CalculateCore(ResultAccumulator resultAccumulator) { //Get one or more column builders. ColumnBuilder<double> builder = GetColumnBuilder<double>(col.Name); // Perform the calculation and add items to the builder. ... builder.AddItem(2.0) ... // Naming combined with updates, deletions and uniqueness can be a surprisingly tricky thing. // This is one relatively hasslefree way of dealing with naming where the user doesn't get to name the table but // possibly the calculation itself. We let the framework take care of making names unique. // Then the user can only rename the table through the normal rename table interface in Data Table Properties. Alternatively it can // be renamed explicitly by the user in the update step. If the UI wants to pre-check // uniqueness remember the update scenario so you don't include the tablename you are about to update in the taken names. string targetTableName = null; if (CalculationResults.MyNewTable == null) { targetTableName = CalculationSettings.GetAncestor<Calculation>().Name; } else { targetTableName = CalculationResults.MyNewTable.Name; } //add a completely new table resultAccumulator.AddTable(MyCalculationResults.CalculationResultsIdentifiers.MyNewTable, targetTableName, myColumnBuilders); //and add some columns to an existing table resultAccumulator.AddColumns(MyCalculationResults.CalculationResultsIdentifiers.MyColumn, CalculationSettings.TableToPutResultIn, builder); }
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CalculationTSettings, TResults Class](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)