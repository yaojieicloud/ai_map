# CalculationTSettings, TResultsGetColumnBuilderTDataValue Method

| CalculationTSettings, TResultsGetColumnBuilderTDataValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets a column builder object which can be used to create a column

            with the given name.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected ColumnBuilder<TDataValue> GetColumnBuilder<TDataValue>( string columnName )
```

##### Parameters
columnNameType:SystemStringThe name of the column to create with the

            builder.
##### Type Parameters
TDataValueThe type of values in the

            column being created by the builder, for exampleInt32orDouble.
##### Return Value
Type:[ColumnBuilder](T_Spotfire_Dxp_Data_Columns_ColumnBuilder_1.md)TDataValueA new column builder.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CalculationTSettings, TResults Class](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)