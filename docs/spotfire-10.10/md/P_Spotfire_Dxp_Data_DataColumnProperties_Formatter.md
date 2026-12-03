# DataColumnPropertiesFormatter Property

| DataColumnPropertiesFormatter Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the value formatter of the column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IDataFormatter Formatter { get; set; }
```

##### Property Value
Type:[IDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)
## Remarks

---
The[IDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)return is read-only. If modifications

            to the formatter's properties are required then first clone the formatter

            and then set the new formatter.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumnProperties Class](T_Spotfire_Dxp_Data_DataColumnProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)