class Profile:
	def __init__(self, full_name, school, year_of_birth, email, city, job, relationship_status):
		self.full_name = full_name
		self.school = school
		self.year_of_birth = year_of_birth
		self.email = email
		self.city = city
		self.job = job
		self.relationship_status = relationship_status

	def display_profile(self):
		print(f"""
			Full name: {self.full_name}
			School: {self.school}
			Year of birth: {self.year_of_birth}
			Email: {self.email}
			City: {self.city}
			Job: {self.job}
			Relationship_status: {self.relationship_status}""")

my_profile = Profile(
	full_name = "Bùi Đỗ Tấn Dũng",
	school = "VAA",
	year_of_birth = 2007,
	email = "tandung61107@gmail.com",
	city = "Hồ Chí Minh",
	job = "Student, Freelancer",
	relationship_status = "Single"
)
my_profile.display_profile()