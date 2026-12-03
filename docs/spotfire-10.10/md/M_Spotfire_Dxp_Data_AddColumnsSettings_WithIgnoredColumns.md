# AddColumnsSettingsWithIgnoredColumns Method

| AddColumnsSettingsWithIgnoredColumns Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a copy of this[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)instance, with new[IgnoredColumns](P_Spotfire_Dxp_Data_AddColumnsSettings_IgnoredColumns.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public AddColumnsSettings WithIgnoredColumns( IEnumerable<DataColumnSignature> ignoredColumns )
```

##### Parameters
ignoredColumnsType:System.Collections.GenericIEnumerable[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)A list of columns in the added data that should not be included in the result.
##### Return Value
Type:[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)A new instance of[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddColumnsSettings Class](T_Spotfire_Dxp_Data_AddColumnsSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)