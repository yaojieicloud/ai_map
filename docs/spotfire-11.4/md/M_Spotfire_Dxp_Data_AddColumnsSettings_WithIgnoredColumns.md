# AddColumnsSettingsWithIgnoredColumns Method

| AddColumnsSettingsWithIgnoredColumns Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a copy of this[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)instance, with new[IgnoredColumns](P_Spotfire_Dxp_Data_AddColumnsSettings_IgnoredColumns.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddColumnsSettings Class](T_Spotfire_Dxp_Data_AddColumnsSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)