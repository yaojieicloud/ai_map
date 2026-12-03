# DataSelectionScope Enumeration

| DataSelectionScope Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Specifies the scope of a[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md). 
            Determines which tables are affected by a setting a selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] [ObsoleteAttribute("This scope is always TableGroup.")] public enum DataSelectionScope
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | TableGroup | 0 | The selection for a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)only affects related tables. |
|   | DataManager | 1 | The selection for a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)affects all tables in theDataManager. |

## Version Information

---

##### 
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)