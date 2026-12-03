# PersistentDataViewDataView Property

| PersistentDataViewDataView Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the data view that is calculated from the other

            parameters.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PersistentDataView Class](T_Spotfire_Dxp_Data_PersistentDataView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)