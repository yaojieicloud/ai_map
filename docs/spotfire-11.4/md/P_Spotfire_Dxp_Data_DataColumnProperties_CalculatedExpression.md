# DataColumnPropertiesCalculatedExpression Property

| DataColumnPropertiesCalculatedExpression Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the derived expression of the column.

            The calculated expression is the expression text after preprocessing the original expression ([Expression](P_Spotfire_Dxp_Data_DataColumnProperties_Expression.md)).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnProperties Class](T_Spotfire_Dxp_Data_DataColumnProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)