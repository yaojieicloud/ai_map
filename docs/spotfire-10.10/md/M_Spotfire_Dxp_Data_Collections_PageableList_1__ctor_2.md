# PageableListT Constructor (PageableListSettings, IEnumerableT)

| PageableListT Constructor (PageableListSettings, IEnumerableT) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)class that contains elements copied from the specified collection.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public PageableList( PageableListSettings settings, IEnumerable<T> values )
```

##### Parameters
settingsType:[Spotfire.Dxp.Data.CollectionsPageableListSettings](T_Spotfire_Dxp_Data_Collections_PageableListSettings.md)The settings to apply to the list. 

            The settings are only used to initialize the list. No reference to the object is kept.valuesType:System.Collections.GenericIEnumerable[T](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)The collection whose elements are copied to the new list.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if<T>is an unsupported type |
| ArgumentNullException | Thrown ifvaluescollection isnull. |

## Remarks

---
If[CanReplaceValue](P_Spotfire_Dxp_Data_Collections_PageableListSettings_CanReplaceValue.md)is false the only allowed operations to 

            update values are[Add(T)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Add_1.md)and[Add(Object)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Add.md)
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)PageableListT Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)