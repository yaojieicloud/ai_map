# PreferenceObjectServiceFindT Method

| PreferenceObjectServiceFindT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Finds the one and only[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)in the class 

            defined byclassNamethat has the same value asvalueand the id asobjectId. If

            no such object is not found, the first object in the class that has

            the same value as T will be returned even if it 

            doesn't have the same id asobjectId. If no object with 

            the same value as T is found, a default object

            defined for the class will be returned.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public PreferenceObjectIdentifier Find<T>( string className, T value, PreferenceObjectIdentifier objectId )
```

##### Parameters
classNameType:SystemStringThe name of the preference class for which the object will be found.valueType:TThe value of the preference object to compare with.objectIdType:[Spotfire.Dxp.Framework.PreferencesPreferenceObjectIdentifier](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectIdentifier.md)The id of the preference object to compare with.
##### Type Parameters
TThe type of the preference value for this preference object.
##### Return Value
Type:[PreferenceObjectIdentifier](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectIdentifier.md)The preference object that match the class, value and id

            given byclassName,value,

            andobjectId. If no exact match is found, a best match

            is performed (see above).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifvalue,classNameorobjectIdisnull. |
| ArgumentException | IfclassNameis an empty string, if the preference class is not defined, or if T is of wrong type. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)