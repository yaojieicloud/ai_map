# PreferenceBaseOnPropertyChanged Method

| PreferenceBaseOnPropertyChanged Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to perform desired operations when a 

            the value of a property has changed.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceBase Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)