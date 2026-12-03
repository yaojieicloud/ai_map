# PreferenceObjectServiceFindAllT Method

| PreferenceObjectServiceFindAllT Method | Spotfire 15.1 API Reference |
| --- | --- |
Finds all Preference Objects in the class defined byclassNamethat have the same value asvalueand returns the identifiers of the objects

            found. Note that it is very important for the typeTto override theEquals(Object)method with an

            appropriate implementation, since that

            implementation alone affects the objects will match the given search 

            condition object,value.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ReadOnlyCollection<PreferenceObjectIdentifier> FindAll<T>( string className, T value )
```

##### Parameters
classNameType:SystemStringThe name of the preference class in which the search operation will

            be executed.valueType:TThe value of the preference object to compare with. The Equals

            method of the object will be used to match objects in the given

            preference class.
##### Type Parameters
TThe type of the preference value for this preference object.
##### Return Value
Type:ReadOnlyCollection[PreferenceObjectIdentifier](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectIdentifier.md)A read-only collection consisiting of preference objects that 

            match the class and value given byclassNameandvalue.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | IfvalueorclassNameisnull. |
| ArgumentException | IfclassNameis an empty string, if the preference class is not defined, or if T is of wrong type (for example does not match the type that was previously registered with the given class). |

## Remarks

---
Objects of typeTmust override theEquals(Object).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)