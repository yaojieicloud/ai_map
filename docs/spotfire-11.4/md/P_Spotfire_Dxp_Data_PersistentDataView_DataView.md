# PersistentDataViewDataView Property

| PersistentDataViewDataView Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the data view that is calculated from the other

            parameters.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PersistentDataView Class](T_Spotfire_Dxp_Data_PersistentDataView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)