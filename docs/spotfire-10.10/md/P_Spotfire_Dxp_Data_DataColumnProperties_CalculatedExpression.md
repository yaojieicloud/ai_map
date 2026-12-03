# DataColumnPropertiesCalculatedExpression Property

| DataColumnPropertiesCalculatedExpression Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the derived expression of the column.

            The calculated expression is the expression text after preprocessing the original expression ([Expression](P_Spotfire_Dxp_Data_DataColumnProperties_Expression.md)).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public string CalculatedExpression { get; }
```

##### Property Value
Type:String
## Remarks

---
Automatic column name changes, e.g., changing case of column names have also been applied to the calculated expression.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumnProperties Class](T_Spotfire_Dxp_Data_DataColumnProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)