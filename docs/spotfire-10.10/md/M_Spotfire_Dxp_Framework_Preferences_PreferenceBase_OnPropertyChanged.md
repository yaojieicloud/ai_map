# PreferenceBaseOnPropertyChanged Method

| PreferenceBaseOnPropertyChanged Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to perform desired operations when a 

            the value of a property has changed.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual void OnPropertyChanged( PropertyChangedEventArgs args )
```

##### Parameters
argsType:System.ComponentModelPropertyChangedEventArgsEvent arguments containing the name of the property.
## Remarks

---
If this method is overridden,base.OnPropertyChangedmust be

            the first call of your method.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PreferenceBase Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)