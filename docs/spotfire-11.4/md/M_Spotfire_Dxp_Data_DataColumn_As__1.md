# DataColumnAsT Method

| DataColumnAsT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a representation of the[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)for modification of properties that are not part of a standard[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md). If this is a calculated column then

            the[CalculatedColumn](T_Spotfire_Dxp_Data_CalculatedColumn.md)class can be retrieved from

            this method. If this is a tags column then the[TagsColumn](T_Spotfire_Dxp_Data_TagsColumn.md)class can be retrieved and if this is

            a hierarchy column then the[HierarchyColumn](T_Spotfire_Dxp_Data_HierarchyColumn.md)class can be retrieved. If this is a result column then the[ResultColumn](T_Spotfire_Dxp_Data_ResultColumn.md)class can be retrieved. The classes

            which can be retrieved will be extended in the future.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public T As<T>()
```

##### Type Parameters
TThe requested type.
##### Return Value
Type:TAn object of the requested type.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)cannot supply a class of the given type. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumn Class](T_Spotfire_Dxp_Data_DataColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)