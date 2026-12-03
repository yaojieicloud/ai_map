# DataColumnAsT Method

| DataColumnAsT Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets a representation of the[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)for modification of properties that are not part of a standard[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md). If this is a calculated column then

            the[CalculatedColumn](T_Spotfire_Dxp_Data_CalculatedColumn.md)class can be retrieved from

            this method. If this is a tags column then the[TagsColumn](T_Spotfire_Dxp_Data_TagsColumn.md)class can be retrieved and if this is

            a hierarchy column then the[HierarchyColumn](T_Spotfire_Dxp_Data_HierarchyColumn.md)class can be retrieved. If this is a result column then the[ResultColumn](T_Spotfire_Dxp_Data_ResultColumn.md)class can be retrieved. The classes

            which can be retrieved will be extended in the future.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataColumn Class](T_Spotfire_Dxp_Data_DataColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)