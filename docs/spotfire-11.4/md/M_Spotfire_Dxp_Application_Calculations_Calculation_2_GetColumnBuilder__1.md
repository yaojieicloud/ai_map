# CalculationTSettings, TResultsGetColumnBuilderTDataValue Method

| CalculationTSettings, TResultsGetColumnBuilderTDataValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a column builder object which can be used to create a column

            with the given name.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculationTSettings, TResults Class](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)