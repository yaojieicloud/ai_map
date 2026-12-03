# PreferenceBaseOnPropertyChanged Method

| PreferenceBaseOnPropertyChanged Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to perform desired operations when a 

            the value of a property has changed.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferenceBase Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)