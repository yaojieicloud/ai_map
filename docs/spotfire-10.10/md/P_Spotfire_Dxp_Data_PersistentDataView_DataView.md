# PersistentDataViewDataView Property

| PersistentDataViewDataView Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the data view that is calculated from the other

            parameters.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataView DataView { get; }
```

##### Property Value
Type:[DataView](T_Spotfire_Dxp_Data_DataView.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown when the[PersistentDataView](T_Spotfire_Dxp_Data_PersistentDataView.md)is not attached. |

## Remarks

---
Note that the[PersistentDataView](T_Spotfire_Dxp_Data_PersistentDataView.md)has to be attached (that is, assigned to an UndoableProperty)

            before it can be retrieved.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PersistentDataView Class](T_Spotfire_Dxp_Data_PersistentDataView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)