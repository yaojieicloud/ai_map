# DataTableCollectionCanReloadAllData Method

| DataTableCollectionCanReloadAllData Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a value indicating whether any data tables can be reloaded using the[ReloadAllData](M_Spotfire_Dxp_Data_DataTableCollection_ReloadAllData.md)method.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool CanReloadAllData()
```

##### Return Value
Type:BooleanTrue if any data table can be reloaded; false otherwise.
## Remarks

---
Reloading data might not be possible if the data table contains parts that cannot be reloaded,

            such as clipboard data.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)CanReloadAllData Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)