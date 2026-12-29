from jsp_instance_utils.instance_loader import available_instances, load_instance

# load an instance by its name
ft10 = load_instance("ft10")

machine_matrix, processing_times = ft10

print(f"""
The machine matrix of instance 'ft10' is:
{machine_matrix}

The processing times of instance 'ft10' are:
{processing_times}
""")

# list the names of all instances that can be loaded, for example to select all instances of a family
instance_names = available_instances()
ft_instance_names = [name for name in instance_names if name.startswith("ft")]

print(f"number of available instances: {len(instance_names)}")
print(f"instances of the ft family: {ft_instance_names}")

# an unknown name raises a ValueError
try:
    load_instance("ft11")
except ValueError as e:
    print(f"error: {e}")

if __name__ == '__main__':
    pass
