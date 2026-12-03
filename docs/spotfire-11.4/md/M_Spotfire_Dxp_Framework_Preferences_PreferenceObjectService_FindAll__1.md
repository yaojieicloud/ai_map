# PreferenceObjectServiceFindAllT Method

| PreferenceObjectServiceFindAllT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Finds all Preference Objects in the class defined byclassNamethat have the same value asvalueand returns the identifiers of the objects

            found. Note that it is very important for the typeTto override theEquals(Object)method with an

            appropriate implementation, since that

            implementation alone affects the objects will match the given search 

            condition object,value.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)