# DataColumnAsT Method

| DataColumnAsT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a representation of the[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)for modification of properties that are not part of a standard[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md). If this is a calculated column then

            the[CalculatedColumn](T_Spotfire_Dxp_Data_CalculatedColumn.md)class can be retrieved from

            this method. If this is a tags column then the[TagsColumn](T_Spotfire_Dxp_Data_TagsColumn.md)class can be retrieved and if this is

            a hierarchy column then the[HierarchyColumn](T_Spotfire_Dxp_Data_HierarchyColumn.md)class can be retrieved. If this is a result column then the[ResultColumn](T_Spotfire_Dxp_Data_ResultColumn.md)class can be retrieved. The classes

            which can be retrieved will be extended in the future.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumn Class](T_Spotfire_Dxp_Data_DataColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)