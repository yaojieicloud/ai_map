# CalculationTSettings, TResultsGetColumnBuilderTDataValue Method

| CalculationTSettings, TResultsGetColumnBuilderTDataValue Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a column builder object which can be used to create a column

            with the given name.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationTSettings, TResults Class](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)