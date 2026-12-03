# DataColumnPropertiesFormatter Property

| DataColumnPropertiesFormatter Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the value formatter of the column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnProperties Class](T_Spotfire_Dxp_Data_DataColumnProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)