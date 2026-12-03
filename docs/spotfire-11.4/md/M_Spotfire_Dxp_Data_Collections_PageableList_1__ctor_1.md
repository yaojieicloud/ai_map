# PageableListT Constructor (PageableListSettings)

| PageableListT Constructor (PageableListSettings) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)class that is empty.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public PageableList( PageableListSettings settings )
```

##### Parameters
settingsType:[Spotfire.Dxp.Data.CollectionsPageableListSettings](T_Spotfire_Dxp_Data_Collections_PageableListSettings.md)The settings to apply to the list. 

            The settings are only used to initialize the list. No reference to the object is kept.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if<T>is an unsupported type |

## Remarks

---
If[CanReplaceValue](P_Spotfire_Dxp_Data_Collections_PageableListSettings_CanReplaceValue.md)is false the only allowed operations to 

            update values are[Add(T)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Add_1.md)and[Add(Object)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Add.md)
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)PageableListT Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)